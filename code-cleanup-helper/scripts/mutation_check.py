#!/usr/bin/env python3
"""證明測試真的守得住：把程式故意改壞（突變），測試一定要紅；全綠＝測試沒在守。

    python scripts/mutation_check.py scripts/mutations.json

mutations.json：
  [{"target": "scripts/x.py", "test": ["scripts/x_regression.py", "--cases", "20"],
    "mutants": [{"id": "M1", "why": "拿掉偷改檢查", "old": "原文（必須剛好出現一次）", "new": "改壞後"}]}]

每個突變：複製 target 到暫存檔 → 換字 → `python <test> --impl <突變檔>` → exit 必須非 0。
突變的 old 找不到或出現不只一次 = 突變表過期，直接算失敗（不准默默跳過）。
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    spec = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    survived, broken = [], []
    for group in spec:
        target = ROOT / group["target"]
        source = target.read_text(encoding="utf-8")
        for m in group["mutants"]:
            if source.count(m["old"]) != 1:
                broken.append(f"{m['id']} 的 old 在 {group['target']} 出現 {source.count(m['old'])} 次（突變表過期）")
                continue
            with tempfile.TemporaryDirectory(prefix="mutant_") as tmp:
                mutant = Path(tmp) / target.name
                mutant.write_text(source.replace(m["old"], m["new"]), encoding="utf-8")
                cmd = [sys.executable, str(ROOT / group["test"][0]), *group["test"][1:], "--impl", str(mutant)]
                proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=900)
            red = [l for l in proc.stdout.splitlines() if l.startswith("[FAIL]")]
            if proc.returncode == 0:
                survived.append(f"{m['id']}（{m['why']}）")
                print(f"[SURVIVED] {m['id']} {m['why']} — 測試沒抓到")
            else:
                print(f"[KILLED]   {m['id']} {m['why']} — {red[0][:120] if red else 'exit ' + str(proc.returncode)}")
    for b in broken:
        print(f"[BROKEN]   {b}")
    if survived or broken:
        print(f"RED: {len(survived)} 個突變沒被抓到、{len(broken)} 個突變表過期")
        return 1
    print("GREEN: 每個突變都被測試抓到")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    raise SystemExit(main(sys.argv))
