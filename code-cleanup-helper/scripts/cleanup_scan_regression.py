#!/usr/bin/env python3
"""cleanup_scan.py 的性質測試（隨機大量輸入，標準庫 random，固定 seed 可重現）。

每一條性質都是「所有情況都要成立的規則」，不是單一例子。
修 bug 的性質要能「修前紅」：拿舊版跑一次要失敗。

    python scripts/cleanup_scan_regression.py                     # 測現在的版本
    python scripts/cleanup_scan_regression.py --impl <舊版.py>    # 修前紅的證據
    python scripts/cleanup_scan_regression.py --cases 200 --seed 7

性質（P# 對到 CHANGELOG 的 bug 編號）：
  P1 掃描範圍只由目標資料夾和明確參數決定（外層或目標裡的舊專案設定檔不准偷偷縮小範圍）
  P2 不准偷偷截斷：檔數超過上限要明講；斷鏈／規則漂移有幾個就報幾個
  P3 用網址編碼（%20、中文）寫的連結，檔案存在就不准報斷鏈
  P4 大小寫不同的連結一律算斷鏈（Windows 開得起來，Mac／GitHub 開不起來）；大小寫完全對的不准報
  P5 任何文字內容都不准讓掃描器當掉；cp950 終端跑子程序 exit 0
  P6 同一棵樹掃兩次結果逐字相同；結果依嚴重度排序
  P7 --strict：有 CRITICAL 才非 0 結束（新功能，不是修 bug）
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
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
CJK = "的一是在不了有和人這中大為上個國我以要他時來用們生到作地於出就分對成會可主發年動同工也能下過子說產種面而方後多定行學法所民得經十三之進著等部度家電力裡如水化高自二理起小物現實加量都兩體制機當使點從業本去把性好應開它合還因由其些然前外天政四日那社義事平形相全表間樣與關各重新線內數正心反你明看原又麼利比或但質氣第向道命此變條只沒結解問意建月公無系軍很情者最立代想已通並提直題黨程展五果料象員革位入常文總次品式活設及管特件長求老頭基資邊流路級少圖山統接知較將組見計別她手角期根論運農指幾九區強放決西被幹做必戰先回則任取據處隊南給色光門即保治北造百規熱領七海口東導器壓志世金增爭濟階油思術極交受聯什認六共權收證改清己美再採轉更單風切打白教速花帶安場身車例真務具萬每目至達走積示議聲報鬥完類八離華名確才科張信馬節話米整空元況今集溫傳土許步群廣石記需段研界拉林律叫且究觀越織裝影算低持音眾書布复容兒須際商非驗連斷深難近礦千週委素技備半辦青省列習響約支般史感勞便團往酸歷市克何除消構府稱太準精值號率族維劃選標寫存候毛親快效斯院查江型眼王按格養易置派層片始卻專狀育廠京識適屬圓包火住調滿縣局照參紅細引聽該鐵價嚴"
SIMPLIFIED = "户这们个时说对为发过还来经与现会实动产机业"
EMOJI = "😀🎬🚀✅⚠️🔥"


def load_impl(path: Path):
    spec = importlib.util.spec_from_file_location("cleanup_scan_under_test", path)
    if spec is None or spec.loader is None:
        raise SystemExit(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def write(root: Path, rel: str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def rand_name(rng: random.Random, pool: str = string.ascii_lowercase, n: tuple = (3, 9)) -> str:
    return "".join(rng.choice(pool) for _ in range(rng.randint(*n)))


def scan_files(mod, root: Path, max_files: int):
    rep = mod.scan(str(root), max_files)
    return rep


def text_file_count(root: Path, mod) -> int:
    total = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in mod.SKIP_DIRS]
        total += sum(1 for f in filenames if os.path.splitext(f)[1].lower() in mod.TEXT_EXT
                     and (Path(dirpath) / f).stat().st_size > 0)
    return total


class Runner:
    def __init__(self, mod, cases: int, seed: int):
        self.mod, self.cases, self.seed = mod, cases, seed
        self.failures: list[str] = []

    def prop(self, name, fn, cases=None):
        rng = random.Random(f"{self.seed}:{name}")
        n = cases or self.cases
        for i in range(n):
            tmp = Path(tempfile.mkdtemp(prefix="csprop_"))
            try:
                problem = fn(rng, tmp)
            except Exception as exc:  # 當掉也算反例
                problem = f"exception {type(exc).__name__}: {exc}"
            finally:
                shutil.rmtree(tmp, ignore_errors=True)
            if problem:
                self.failures.append(name)
                print(f"[FAIL] {name} case {i + 1}/{n}: {problem}")
                return
        print(f"[PASS] {name} ({n} cases)")


# ---------------------------------------------------------------- 性質

def p1_scope(mod):
    def run(rng, tmp):
        target = tmp / "work"
        n = rng.randint(2, 12)
        for _ in range(n):
            depth = rng.randint(0, 2)
            rel = "/".join(rand_name(rng) for _ in range(depth)) + ("/" if depth else "") + rand_name(rng) + ".md"
            write(target, rel, "# note\n" + rand_name(rng, n=(5, 20)) + "\n")
        manifest = {"audit": {"source_roots": [rand_name(rng)], "ignore_globs": ["**/*.md"] if rng.random() < .5 else []},
                    "budgets": {}}
        place = rng.choice(["parent", "target"])
        holder = tmp if place == "parent" else target
        (holder / "AUTOPILOT_MANIFEST.json").write_text(json.dumps(manifest), encoding="utf-8")
        expected = text_file_count(target, mod)
        got = scan_files(mod, target, 10_000)["files"]
        if got != expected:
            return f"manifest in {place} shrank scope: scanned {got} of {expected} files"
    return run


def p2_truncation(mod):
    def run(rng, tmp):
        n = rng.randint(1, 60)
        for i in range(n):
            write(tmp, f"d{i % 4}/f{i}.md", f"# file {i}\n")
        cap = rng.randint(1, 80)
        rep = scan_files(mod, tmp, cap)
        if rep["files"] < n:
            serious = [f for f in rep["findings"] if f["severity"] in ("CRITICAL", "HIGH")]
            if not rep.get("truncated") or not serious:
                return f"{n} files, cap {cap}: scanned {rep['files']} silently (truncated flag/serious finding missing)"
    return run


def p2_all_broken_links(mod):
    def run(rng, tmp):
        broken = rng.randint(1, 80)
        lines = [f"- [x{i}](missing/{rand_name(rng)}{i}.md)" for i in range(broken)]
        write(tmp, "README.md", "# links\n" + "\n".join(lines) + "\n")
        got = sum(1 for f in scan_files(mod, tmp, 10_000)["findings"] if f["dim"] == "D7")
        if got != broken:
            return f"{broken} broken links, reported {got}"
    return run


def p2_all_drift(mod):
    pool_a, pool_b = CJK[:150], CJK[150:300]
    def run(rng, tmp):
        k = rng.randint(1, 30)
        a, b = [], []
        for i in range(k):
            rid = f"M{100 + i}"
            a.append(f"{rid}：" + "".join(rng.choice(pool_a) for _ in range(24)))
            b.append(f"{rid}：" + "".join(rng.choice(pool_b) for _ in range(24)))
        write(tmp, "mod/rules.md", "# rules\n" + "\n".join(a) + "\n")
        write(tmp, "mod/notes.md", "# notes\n" + "\n".join(b) + "\n")
        got = sum(1 for f in scan_files(mod, tmp, 10_000)["findings"] if f["dim"] == "D10")
        if got != k:
            return f"{k} drifting rules, reported {got}"
    return run


def p3_encoded_links(mod):
    pool = string.ascii_letters + "  _-" + CJK[:40]
    def run(rng, tmp):
        name = rand_name(rng, pool, (2, 10)).strip() or "x"
        name = name + rng.choice([".md", ".png", ".txt"])
        sub = rng.choice(["", "docs/", "資料 夾/"])
        (tmp / sub).mkdir(parents=True, exist_ok=True)
        (tmp / sub / name).write_bytes(b"ok\n")
        link = urllib.parse.quote(sub + name)
        write(tmp, "README.md", f"# t\n[a]({link})\n")
        hits = [f for f in scan_files(mod, tmp, 10_000)["findings"] if f["dim"] == "D7"]
        if hits:
            return f"existing file {sub + name!r} linked as {link!r} reported broken"
    return run


def p4_case_exact(mod):
    def run(rng, tmp):
        name = "".join(rng.choice([c.lower(), c.upper()]) for c in rand_name(rng, n=(4, 10))) + ".md"
        sub = rng.choice(["", "Docs/", "docs/Ref/"])
        write(tmp, sub + name, "ok\n")
        exact = sub + name
        variant = "".join(c.swapcase() if rng.random() < .5 else c for c in exact)
        if variant == exact:
            variant = exact[0].swapcase() + exact[1:] if exact[0].isalpha() else exact.upper()
        if variant == exact:
            return None
        write(tmp, "README.md", f"# t\n[ok]({exact})\n[bad]({variant})\n")
        hits = [f for f in scan_files(mod, tmp, 10_000)["findings"] if f["dim"] == "D7"]
        details = " ".join(f["detail"] for f in hits)
        if len(hits) != 1 or "](" + variant + ")" not in details:
            return f"exact {exact!r} / variant {variant!r}: D7 findings {[f['detail'] for f in hits]}"
    return run


def p5_never_crash(mod):
    pool = CJK + SIMPLIFIED + EMOJI + string.printable + "​﻿\x00\x07"
    def run(rng, tmp):
        for i in range(rng.randint(1, 6)):
            text = "".join(rng.choice(pool) for _ in range(rng.randint(0, 400)))
            ext = rng.choice([".md", ".py", ".json", ".txt"])
            path = tmp / f"f{i}{ext}"
            if rng.random() < .2:
                path.write_bytes(bytes(rng.randrange(256) for _ in range(200)))
            else:
                path.write_text(text, encoding="utf-8", errors="surrogatepass")
        rep = scan_files(mod, tmp, 10_000)
        json.dumps(rep, ensure_ascii=False)
        mod.format_report(rep)
    return run


def p5_cp950_subprocess(impl: Path):
    def run(rng, tmp):
        write(tmp, "mod/a.md", "R1：" + "".join(rng.choice(SIMPLIFIED + EMOJI) for _ in range(30)) + "\n")
        write(tmp, "mod/b.md", "R1：" + "".join(rng.choice(CJK) for _ in range(30)) + "\n")
        env = {**os.environ, "PYTHONIOENCODING": "cp950"}
        env.pop("PYTHONUTF8", None)
        proc = subprocess.run([sys.executable, str(impl), str(tmp)], capture_output=True, env=env, timeout=120)
        if proc.returncode != 0:
            return f"exit {proc.returncode}: {proc.stderr.decode('utf-8', 'replace')[-300:]}"
    return run


def p6_deterministic(mod):
    def run(rng, tmp):
        for i in range(rng.randint(1, 15)):
            write(tmp, f"{rand_name(rng)}/{rand_name(rng)}.md",
                  rng.choice(["R1：甲乙丙丁戊己庚辛壬癸子丑寅卯", "[x](nope/a.md)", "v1.2.3", "TODO 待建 裁決"]) + "\n")
        a = scan_files(mod, tmp, 10_000)
        b = scan_files(mod, tmp, 10_000)
        if json.dumps(a, sort_keys=True) != json.dumps(b, sort_keys=True):
            return "two scans differ"
        order = [mod.SEVERITY_ORDER[f["severity"]] for f in a["findings"]]
        if order != sorted(order):
            return f"not sorted by severity: {order}"
    return run


def p7_strict_exit(impl: Path):
    def run(rng, tmp):
        broken = rng.random() < .5
        write(tmp, "README.md", "# t\n" + ("[x](nope/missing.md)\n" if broken else "ok\n"))
        proc = subprocess.run([sys.executable, str(impl), str(tmp), "--strict"], capture_output=True, timeout=120)
        want = 1 if broken else 0
        if proc.returncode != want:
            return f"broken={broken}: exit {proc.returncode}, want {want}"
    return run


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--impl", type=Path, default=HERE / "cleanup_scan.py")
    parser.add_argument("--cases", type=int, default=60)
    parser.add_argument("--seed", type=int, default=20261203)
    args = parser.parse_args()
    impl = args.impl.resolve()
    mod = load_impl(impl)
    r = Runner(mod, args.cases, args.seed)
    print(f"impl: {impl}\nseed: {args.seed}  cases: {args.cases}")
    r.prop("P1 scope only from target", p1_scope(mod))
    r.prop("P2 no silent file truncation", p2_truncation(mod))
    r.prop("P2 every broken link reported", p2_all_broken_links(mod))
    r.prop("P2 every drifting rule reported", p2_all_drift(mod), cases=max(5, args.cases // 3))
    r.prop("P3 url-encoded links resolve", p3_encoded_links(mod))
    r.prop("P4 link case must match exactly", p4_case_exact(mod))
    r.prop("P5 never crashes on any text", p5_never_crash(mod))
    r.prop("P5 cp950 subprocess exit 0", p5_cp950_subprocess(impl), cases=3)
    r.prop("P6 deterministic and severity-sorted", p6_deterministic(mod))
    r.prop("P7 --strict exit code", p7_strict_exit(impl), cases=4)
    if r.failures:
        print(f"RED: {len(r.failures)} propert{'y' if len(r.failures) == 1 else 'ies'} failed: {', '.join(r.failures)}")
        return 1
    print("GREEN: all properties hold")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    raise SystemExit(main())
