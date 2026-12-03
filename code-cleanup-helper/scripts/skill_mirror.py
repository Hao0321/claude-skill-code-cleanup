#!/usr/bin/env python3
"""技能「正本 → 副本」同步與偷改檢查（只有一份正本，副本一律由這支產生）。

    python scripts/skill_mirror.py --check                 # 兩邊有沒有偷改／沒同步；有問題 exit 1
    python scripts/skill_mirror.py --write                 # 正本 → 副本；副本被偷改就拒絕
    python scripts/skill_mirror.py --write --quarantine    # 副本裡的偷改先搬到正本 .rd/mirror-quarantine/ 保存再覆蓋
    python scripts/skill_mirror.py --check --config <檔>   # 預設讀同資料夾的 skill_mirror.json

設定（skill_mirror.json，私人檔，不進公開版）：
    {"pairs": [{"name": "...", "canonical": "~/...", "mirror": "~/...", "mode": "copy" | "junction"}],
     "exclude": [".rd/**", "**/__pycache__/**", ...]}

copy 模式：副本根目錄放 `.mirror-manifest.json`（同步當下每個檔的 SHA-256）。
  MIRROR_TAMPERED  副本的檔和上次同步的不一樣（有人直接改副本）
  MIRROR_EXTRA     副本多了上次同步沒有的檔
  MIRROR_MISSING   副本少了上次同步有的檔
  CANONICAL_CHANGED 正本改了還沒同步（不是偷改，是忘了跑 --write）
  NO_MANIFEST      副本不是這支產生的（第一次接管，或手工做的）
junction 模式：副本必須是指向正本的連結（LINK_OK）；不是連結、指錯地方都算失敗。
  junction 模式不會自己建立或刪除連結（順著連結刪除會刪到正本內容）。

安全：副本根目錄或裡面的資料夾是連結時，copy 模式一律拒絕寫入（避免穿過連結寫進正本）。
"""
from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

MANIFEST = ".mirror-manifest.json"
DEFAULT_EXCLUDE = [".rd/**", "**/.rd/**", "__pycache__/**", "**/__pycache__/**", "*.pyc", "**/*.pyc",
                   ".cleanup-evidence/**", MANIFEST, ".public-sync*", "**/.sync-*"]


class MirrorError(Exception):
    pass


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def is_link(path: Path) -> bool:
    """symlink 或 Windows junction（reparse point）。"""
    if path.is_symlink():
        return True
    is_junction = getattr(os.path, "isjunction", None)  # Python 3.12+
    if is_junction and is_junction(path):
        return True
    try:
        attrs = os.lstat(path).st_file_attributes  # type: ignore[attr-defined]
        return bool(attrs & 0x400)  # FILE_ATTRIBUTE_REPARSE_POINT
    except (AttributeError, OSError):
        return False


def excluded(rel: str, patterns: list[str]) -> bool:
    return any(fnmatch.fnmatch(rel, p) for p in patterns)


def tree(root: Path, patterns: list[str]) -> dict[str, str]:
    """rel（/ 分隔）→ sha256；遇到連結資料夾直接報錯，不跟進去。"""
    out: dict[str, str] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        base = Path(dirpath)
        for d in list(dirnames):
            rel = (base / d).relative_to(root).as_posix()
            if excluded(rel + "/", patterns) or excluded(rel + "/x", patterns):
                dirnames.remove(d)
            elif is_link(base / d):
                raise MirrorError(f"資料夾是連結，不跟進去：{base / d}")
        for f in filenames:
            rel = (base / f).relative_to(root).as_posix()
            if not excluded(rel, patterns):
                out[rel] = sha256(base / f)
    return dict(sorted(out.items()))


def load_config(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    pairs = data.get("pairs")
    if not isinstance(pairs, list) or not pairs:
        raise MirrorError(f"{path}: pairs 必須是非空清單")
    for p in pairs:
        if p.get("mode") not in ("copy", "junction") or not p.get("canonical") or not p.get("mirror"):
            raise MirrorError(f"{path}: 每組都要 canonical、mirror、mode(copy|junction)：{p}")
    data["exclude"] = list(dict.fromkeys(DEFAULT_EXCLUDE + list(data.get("exclude", []))))
    return data


def expand(raw: str, base: Path) -> Path:
    p = Path(os.path.expandvars(os.path.expanduser(raw)))
    return p if p.is_absolute() else (base / p)


def read_manifest(mirror: Path) -> dict | None:
    m = mirror / MANIFEST
    if not m.is_file():
        return None
    data = json.loads(m.read_text(encoding="utf-8"))
    if data.get("schema") != 1 or not isinstance(data.get("files"), dict):
        raise MirrorError(f"{m}: manifest 格式不對")
    return data


def check_pair(pair: dict, patterns: list[str], base: Path) -> list[tuple[str, str]]:
    """回傳 [(代碼, 說明)]；空清單 = 一致。"""
    canonical, mirror = expand(pair["canonical"], base), expand(pair["mirror"], base)
    if not (canonical / "SKILL.md").is_file():
        return [("CANONICAL_MISSING", f"正本沒有 SKILL.md：{canonical}")]
    if pair["mode"] == "junction":
        if not mirror.exists() and not is_link(mirror):
            return [("LINK_MISSING", f"副本不存在：{mirror}")]
        if not is_link(mirror):
            return [("NOT_A_LINK", f"副本應該是指向正本的連結，現在是一般資料夾：{mirror}")]
        if os.path.normcase(str(mirror.resolve())) != os.path.normcase(str(canonical.resolve())):
            return [("WRONG_TARGET", f"副本連結指向 {mirror.resolve()}，應該是 {canonical.resolve()}")]
        return []
    if is_link(mirror):
        return [("MIRROR_IS_LINK", f"copy 模式的副本不准是連結：{mirror}")]
    if not mirror.is_dir():
        return [("NO_MANIFEST", f"副本不存在：{mirror}")]
    manifest = read_manifest(mirror)
    if manifest is None:
        return [("NO_MANIFEST", f"副本不是同步腳本產生的（沒有 {MANIFEST}）：{mirror}")]
    recorded: dict[str, str] = manifest["files"]
    problems: list[tuple[str, str]] = []
    actual = tree(mirror, patterns)
    for rel in sorted(set(recorded) | set(actual)):
        if rel not in actual:
            problems.append(("MIRROR_MISSING", f"副本少了 {rel}"))
        elif rel not in recorded:
            problems.append(("MIRROR_EXTRA", f"副本多了 {rel}（直接加在副本上）"))
        elif actual[rel] != recorded[rel]:
            problems.append(("MIRROR_TAMPERED", f"副本的 {rel} 被直接改過"))
    source = tree(canonical, patterns)
    for rel in sorted(set(recorded) | set(source)):
        if source.get(rel) != recorded.get(rel):
            state = "新增" if rel not in recorded else ("刪除" if rel not in source else "修改")
            problems.append(("CANONICAL_CHANGED", f"正本{state}了 {rel}，還沒同步（跑 --write）"))
    return problems


def atomic_copy(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".sync-", dir=dst.parent)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(src.read_bytes())
        shutil.copystat(src, tmp)
        os.replace(tmp, dst)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def write_pair(pair: dict, patterns: list[str], base: Path, quarantine: bool, stamp: str) -> list[str]:
    """正本 → 副本。回傳做了什麼；副本有本地改動又沒給 --quarantine 就丟 MirrorError，什麼都不改。"""
    canonical, mirror = expand(pair["canonical"], base), expand(pair["mirror"], base)
    if pair["mode"] == "junction":
        problems = check_pair(pair, patterns, base)
        if problems:
            raise MirrorError("; ".join(m for _, m in problems) + "（junction 模式不自動改連結，請人工處理）")
        return []
    if is_link(mirror):
        raise MirrorError(f"copy 模式的副本是連結，拒絕寫入（會穿過連結改到別處）：{mirror}")
    source = tree(canonical, patterns)
    manifest = read_manifest(mirror) if mirror.is_dir() else None
    actual = tree(mirror, patterns) if mirror.is_dir() else {}
    recorded = manifest["files"] if manifest else {}
    # 本地改動 = 副本裡「不是上次同步產生、也不是正本現在內容」的東西
    local = sorted(rel for rel, digest in actual.items()
                   if recorded.get(rel) != digest and source.get(rel) != digest)
    done: list[str] = []
    if local:
        if not quarantine:
            raise MirrorError("副本有直接改動，拒絕覆蓋：" + ", ".join(local)
                              + "（確認後加 --quarantine，會先搬到正本 .rd/mirror-quarantine/ 保存）")
        q = canonical / ".rd" / "mirror-quarantine" / stamp / pair.get("name", mirror.name)
        for rel in local:
            target = q / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(mirror / rel), str(target))
            done.append(f"隔離 {rel} → {target}")
    for rel, digest in source.items():
        if actual.get(rel) != digest or rel in local:
            atomic_copy(canonical / rel, mirror / rel)
            done.append(f"寫入 {rel}")
    for rel in sorted(set(actual) - set(source) - set(local)):
        # 走到這裡的一定是「上次同步產生、內容沒被動過」的舊檔（有動過的上面已經隔離）
        (mirror / rel).unlink()
        done.append(f"移除舊產生檔 {rel}")
    value = {"schema": 1, "generated_by": "skill_mirror.py", "canonical": pair["canonical"], "files": source}
    tmp = mirror / (MANIFEST + ".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, mirror / MANIFEST)
    return done


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="技能正本 → 副本同步／偷改檢查")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    parser.add_argument("--quarantine", action="store_true")
    parser.add_argument("--config", type=Path, default=Path(__file__).resolve().with_name("skill_mirror.json"))
    parser.add_argument("--only", help="只處理這個 name")
    args = parser.parse_args(argv)
    try:
        config = load_config(args.config)
    except (OSError, ValueError, MirrorError) as exc:
        print(f"FAIL CONFIG {exc}")
        return 2
    base = args.config.resolve().parent
    stamp = time.strftime("%Y%m%dT%H%M%S")
    failed = False
    for pair in config["pairs"]:
        name = pair.get("name", pair["mirror"])
        if args.only and name != args.only:
            continue
        try:
            if args.write:
                for line in write_pair(pair, config["exclude"], base, args.quarantine, stamp):
                    print(f"  {name}: {line}")
            problems = check_pair(pair, config["exclude"], base)
        except (OSError, MirrorError) as exc:
            problems = [("ERROR", str(exc))]
        if problems:
            failed = True
            for code, msg in problems:
                print(f"FAIL {name} {code} {msg}")
        else:
            print(f"OK   {name} ({pair['mode']})")
    return 1 if failed else 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    raise SystemExit(main())
