#!/usr/bin/env python3
"""skill_mirror.py 的性質測試（隨機檔案樹 × 隨機偷改，標準庫 random，固定 seed）。

    python scripts/skill_mirror_regression.py [--cases 40] [--seed 20261203]

S1 同步後副本和正本逐位元相同、排除的東西（.rd、__pycache__）絕不複製、check 綠
S2 副本任何一種偷改（改一個位元組／加檔／刪檔）check 一定紅，而且點名那個檔
S3 正本改了沒同步，check 一定紅（CANONICAL_CHANGED）；同步後回綠
S4 副本有偷改時 --write 不加 --quarantine：拒絕，而且副本一個位元組都沒動
   加 --quarantine：偷改的內容完整保存在正本 .rd/mirror-quarantine/，副本回到正本內容
S5 同步兩次，第二次什麼都不寫（冪等）
S6 copy 模式的副本是連結：拒絕寫入，正本一個位元組都沒動
S7 junction 模式：指向正本＝綠；指錯／不是連結＝紅
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import random
import shutil
import string
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(impl: Path):
    spec = importlib.util.spec_from_file_location("skill_mirror_under_test", impl)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return mod


def snapshot(root: Path) -> dict[str, bytes]:
    if not root.exists():
        return {}
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def make_link(link: Path, target: Path) -> bool:
    if os.name == "nt":
        try:
            import _winapi
            _winapi.CreateJunction(str(target), str(link))
            return True
        except Exception:
            r = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], capture_output=True)
            return r.returncode == 0
    os.symlink(target, link, target_is_directory=True)
    return True


def remove_link(link: Path) -> None:
    """只拆連結本身（os.rmdir 不會碰到連結指向的內容）。"""
    if link.is_symlink() and os.name != "nt":
        link.unlink()
    else:
        os.rmdir(link)


def random_skill(rng: random.Random, root: Path) -> None:
    (root / "SKILL.md").write_text("---\nname: t\ndescription: t\n---\n" + rng.choice(["甲", "b", "😀"]) * rng.randint(1, 50), encoding="utf-8")
    for _ in range(rng.randint(1, 12)):
        rel = "/".join(rng.choice(["scripts", "references", "references/topics", "profiles", ""]).split("/"))
        name = "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(2, 8))) + rng.choice([".py", ".md", ".json"])
        path = root / rel / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(bytes(rng.randrange(256) for _ in range(rng.randint(0, 300))))
    # 一定要被排除的東西
    (root / ".rd" / "evidence").mkdir(parents=True, exist_ok=True)
    (root / ".rd" / "evidence" / "big.log").write_text("private evidence", encoding="utf-8")
    (root / "scripts" / "__pycache__").mkdir(parents=True, exist_ok=True)
    (root / "scripts" / "__pycache__" / "x.cpython-310.pyc").write_bytes(b"\0pyc")


class Case:
    def __init__(self, mod, rng, tmp: Path, mode="copy"):
        self.mod, self.rng = mod, rng
        self.canonical, self.mirror = tmp / "codex" / "skill", tmp / "claude" / "skill"
        self.canonical.mkdir(parents=True)
        self.mirror.parent.mkdir(parents=True)
        random_skill(rng, self.canonical)
        self.config = tmp / "skill_mirror.json"
        self.config.write_text(json.dumps({"pairs": [{"name": "skill", "canonical": str(self.canonical),
                                                       "mirror": str(self.mirror), "mode": mode}]}), encoding="utf-8")

    def run(self, *flags):
        import contextlib, io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = self.mod.main([*flags, "--config", str(self.config)])
        return code, buf.getvalue()

    def managed(self, root: Path) -> dict[str, bytes]:
        return {k: v for k, v in snapshot(root).items()
                if not k.startswith(".rd/") and "__pycache__" not in k and k != self.mod.MANIFEST}

    def files(self, root: Path) -> list[str]:
        return sorted(self.managed(root))


def s1_roundtrip(mod, rng, tmp):
    c = Case(mod, rng, tmp)
    code, out = c.run("--write")
    if code:
        return f"write failed: {out}"
    if c.managed(c.canonical) != c.managed(c.mirror):
        return "mirror differs from canonical after write"
    leaked = [k for k in snapshot(c.mirror) if k.startswith(".rd/") or "__pycache__" in k]
    if leaked:
        return f"excluded files copied: {leaked}"
    code, out = c.run("--check")
    return None if code == 0 else f"check red right after write: {out}"


def s2_tamper(mod, rng, tmp):
    c = Case(mod, rng, tmp)
    c.run("--write")
    kind = rng.choice(["modify", "add", "delete"])
    if kind == "add":
        rel = "references/" + "".join(rng.choice(string.ascii_lowercase) for _ in range(6)) + "_new.md"
        (c.mirror / rel).parent.mkdir(parents=True, exist_ok=True)
        (c.mirror / rel).write_text("sneaky", encoding="utf-8")
        want = "MIRROR_EXTRA"
    else:
        rel = rng.choice(c.files(c.mirror))
        p = c.mirror / rel
        if kind == "delete":
            p.unlink()
            want = "MIRROR_MISSING"
        else:
            data = bytearray(p.read_bytes() or b"\0")
            i = rng.randrange(len(data))
            data[i] = (data[i] + rng.randint(1, 255)) % 256
            p.write_bytes(bytes(data))
            want = "MIRROR_TAMPERED"
    code, out = c.run("--check")
    if code == 0 or want not in out or rel not in out:
        return f"{kind} {rel}: check exit {code}, output {out!r}"


def s3_canonical_changed(mod, rng, tmp):
    c = Case(mod, rng, tmp)
    c.run("--write")
    rel = rng.choice(c.files(c.canonical))
    (c.canonical / rel).write_bytes((c.canonical / rel).read_bytes() + b"x")
    code, out = c.run("--check")
    if code == 0 or "CANONICAL_CHANGED" not in out or rel not in out:
        return f"canonical edit of {rel} not reported: {out!r}"
    code, out = c.run("--write")
    code2, out2 = c.run("--check")
    if code or code2:
        return f"after re-sync still red: {out} {out2}"


def s4_quarantine(mod, rng, tmp):
    c = Case(mod, rng, tmp)
    c.run("--write")
    rel = rng.choice(c.files(c.mirror))
    secret = f"local edit {rng.random()}".encode()
    (c.mirror / rel).write_bytes(secret)
    rel2 = "notes_local.md"
    (c.mirror / rel2).write_bytes(b"added locally")
    (c.canonical / "SKILL.md").write_bytes((c.canonical / "SKILL.md").read_bytes() + b"\nnew")
    before = snapshot(c.mirror)
    code, out = c.run("--write")
    if code == 0 or snapshot(c.mirror) != before:
        return f"write without --quarantine changed mirror or did not refuse: {out!r}"
    code, out = c.run("--write", "--quarantine")
    if code:
        return f"quarantine write failed: {out}"
    q = list((c.canonical / ".rd" / "mirror-quarantine").rglob(rel.split("/")[-1]))
    kept = [p for p in q if p.read_bytes() == secret]
    kept2 = list((c.canonical / ".rd" / "mirror-quarantine").rglob(rel2))
    if not kept or not kept2:
        return f"quarantine lost local content ({rel}: {len(kept)}, {rel2}: {len(kept2)})"
    if c.managed(c.canonical) != c.managed(c.mirror):
        return "mirror not equal canonical after quarantine write"


def s5_idempotent(mod, rng, tmp):
    c = Case(mod, rng, tmp)
    c.run("--write")
    code, out = c.run("--write")
    writes = [l for l in out.splitlines() if "寫入" in l or "移除" in l or "隔離" in l]
    if code or writes:
        return f"second write not a no-op: {writes or out}"


def s6_link_refused(mod, rng, tmp):
    c = Case(mod, rng, tmp)
    if not make_link(c.mirror, c.canonical):
        return None
    try:
        before = snapshot(c.canonical)
        code, out = c.run("--write")
        if code == 0 or snapshot(c.canonical) != before:
            return f"copy-mode write through link not refused / canonical touched: {out!r}"
    finally:
        remove_link(c.mirror)


def s7_junction_mode(mod, rng, tmp):
    c = Case(mod, rng, tmp, mode="junction")
    other = tmp / "other"
    other.mkdir()
    target, want_ok = rng.choice([(c.canonical, True), (other, False), (None, False)])
    if target is None:
        c.mirror.mkdir()
    elif not make_link(c.mirror, target):
        return None
    try:
        code, out = c.run("--check")
        if (code == 0) != want_ok:
            return f"target={target}: exit {code}, want ok={want_ok}: {out!r}"
    finally:
        if target is not None:
            remove_link(c.mirror)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=int, default=40)
    parser.add_argument("--seed", type=int, default=20261203)
    parser.add_argument("--impl", type=Path, default=HERE / "skill_mirror.py", help="測別的版本（突變檢查用）")
    args = parser.parse_args()
    mod = load(args.impl.resolve())
    failures = []
    for name, fn, n in [("S1 roundtrip", s1_roundtrip, args.cases), ("S2 tamper detected", s2_tamper, args.cases),
                        ("S3 canonical change detected", s3_canonical_changed, args.cases),
                        ("S4 quarantine keeps local edits", s4_quarantine, args.cases),
                        ("S5 idempotent", s5_idempotent, args.cases), ("S6 link refused", s6_link_refused, 5),
                        ("S7 junction mode", s7_junction_mode, 9)]:
        rng = random.Random(f"{args.seed}:{name}")
        for i in range(n):
            tmp = Path(tempfile.mkdtemp(prefix="mirrorprop_"))
            try:
                problem = fn(mod, rng, tmp)
            except Exception as exc:
                problem = f"exception {type(exc).__name__}: {exc}"
            finally:
                shutil.rmtree(tmp, ignore_errors=True)
            if problem:
                print(f"[FAIL] {name} case {i + 1}/{n}: {problem}")
                failures.append(name)
                break
        else:
            print(f"[PASS] {name} ({n} cases)")
    if failures:
        print("RED: " + ", ".join(failures))
        return 1
    print("GREEN: all properties hold")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    raise SystemExit(main())
