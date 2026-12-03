# -*- coding: utf-8 -*-
"""cleanup_scan.py 的例子自測（`python scripts/cleanup_scan.py --selftest` 會呼叫這裡）。

2026-12-03 從 cleanup_scan.py 原樣搬出、拆成四段（純搬移：每條 check 的名稱、斷言、
fixture 都沒改；搬移前後 32 條 [PASS] 逐行相同，見 .rd 紀錄）。原因：本專案自己的
長度關卡（檔案 ≤1000 行、函式 ≤160 行）—— 不加例外，改拆檔。
吃自己的狗糧：叫別人測試的工具要先測自己。隨機大量輸入的性質測試在
cleanup_scan_regression.py。
"""

from __future__ import annotations

import io
import json
import os
import shutil
import subprocess
import sys
import tempfile

import cleanup_scan
from cleanup_scan import (SEVERITY_ORDER, _is_d1_boilerplate, _versions,
                          d12_gate_selfcert, format_report, scan)


def _selftest_fixture_project(check):
    tmp = tempfile.mkdtemp(prefix="cleanupscan_")
    try:
        def w(rel, text):
            p = os.path.join(tmp, rel.replace("/", os.sep))
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with io.open(p, "w", encoding="utf-8") as f:
                f.write(text)
            return p

        dup = "這一整行內容夠長而且會在好幾個檔案裡面重複出現造成 DRY 違反"
        w("alpha/SKILL.md",
          "# alpha\n%s\nR5：所有的決定都必須先經過圓桌會議才可以執行下去\n"
          "見 [壞掉](./nope.md)\n還有 [hi](摳luma>200亮部) 這種筆記記法\nv0.9.0\n" % dup)
        w("alpha/notes.md", "%s\n規則 5：另一套正式編號寫法\nR5：只有策略級才需要開圓桌其餘直接做\n" % dup)
        w("alpha/README.md", "# alpha readme\nv0.1.0\n")
        # v0.4.1 反向 fixture：.py 註解引用 R5 講的是完全不同的事 —— 不得進 D10
        w("alpha/helper.py",
          "# R5：這裡只是程式碼註解在引用規則五順便講實作細節跟定義無關\n"
          "def helper():\n    return 0\n")
        w("alpha/video_log_archive.md",
          "R5：這是已封存的歷史說法不可以被當成目前規則來源互相比對\n")
        # beta 的 R5 是**另一個命名空間**的規則，內容完全不同 —— 不得被判成漂移
        w("beta/README.md",
          "%s\nv0.1.0\nR5：本模組的第五條規則規定所有輸出必須先寫入暫存區再落盤\n" % dup)
        w("beta/thing_gate.py",
          "def _selftest():\n    return 0\n\n"
          "def big():\n" + "    x = 1\n" * 120)
        w("beta/static_copy.py",
          "def invite():\n    return '''\n" + "static invitation copy\n" * 140 + "'''\n")
        w("beta/nested_selftest.py",
          "def _selftest():\n"
          "    def body(check):\n" + "        check(True)\n" * 120 +
          "    return body\n")
        w("beta/ledger.md", "# 裁決台帳\n| 規則 A | 2026 | ⬜ 待建 | doc |\n")

        # .rd/ holds maintenance evidence (old snapshots): never scanned; everything else still is
        w("alpha/.rd/20261015-cleanup/before-source/SKILL.md",
          "# old snapshot\n見 [舊連結](references/gone.md)\n")
        rep = scan(tmp)
        _selftest_fixture_checks(check, rep)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _selftest_fixture_checks(check, rep):
    dims = {f["dim"] for f in rep["findings"]}
    check("D1 duplication detected", "D1" in dims)
    check("D1 ignores one-line implementation boilerplate",
          _is_d1_boilerplate('d = ImageDraw.Draw(im, "RGBA")')
          and _is_d1_boilerplate('def main(argv: list[str] | None = None) -> int:'))
    check("D2 naming rivalry detected", "D2" in dims)
    check("D4 long function detected", any(
        f["dim"] == "D4" and "函數有效邏輯" in f["title"] for f in rep["findings"]))
    check("D4 ignores multiline static copy", not any(
        "static_copy.py" in f["where"] and f["dim"] == "D4" for f in rep["findings"]))
    check("D4 ignores helpers nested in selftest", not any(
        "nested_selftest.py" in f["where"] and f["dim"] == "D4" for f in rep["findings"]))
    check("D7 broken link detected", "D7" in dims)
    check(".rd/ evidence is not scanned", not any(
        ".rd" in f["where"] or "gone.md" in f.get("detail", "") for f in rep["findings"]))
    check("files outside .rd/ are still scanned", any(
        f["dim"] == "D7" and "nope.md" in f.get("detail", "") for f in rep["findings"]))
    check("D8 version drift detected", "D8" in dims)
    # dogfood 回歸（三連踩，見 _versions docstring）
    check("D8 ignores bare numeric constants",
          _versions("THRESHOLD = 0.30\nratio 1.0\n") == set())
    check("D8 ignores prose mentions of a version",
          _versions("算出全庫最新 v9.0.0 這種不存在的版本\n"
                    "為什麼 v0.4 要有這支檔\n") == set())
    check("D8 accepts declarations only",
          _versions("## v0.7.3 - notes") == {(0, 7, 3)}
          and _versions("version: 0.5.1") == {(0, 5, 1)}
          and _versions('__version__ = "1.2.3"') == {(1, 2, 3)})
    check("D10 rule drift detected (R5 says two different things)",
          any(f["dim"] == "D10" and "R5" in f["title"] for f in rep["findings"]))
    # dogfood 回歸：跨命名空間撞同一個 ID **不得**判成漂移
    d10 = [f for f in rep["findings"] if f["dim"] == "D10"]
    check("D10 scoped to one namespace (no cross-skill collision)",
          all("alpha" in f["title"] for f in d10))
    check("D10 ignores changelog rows", not any(
        "訪談落地" in f["detail"] for f in d10))
    # dogfood 回歸：.py 原始碼裡的字串不是 markdown 連結
    check("D7 skips non-markdown files", all(
        f["where"].endswith(".md")
        for f in rep["findings"] if f["dim"] == "D7"))
    # v0.4.1 外部 review 回歸：中文偽連結記法≠斷鏈；.py 引用≠競爭定義
    check("D7 skips prose pseudo-links", not any(
        "摳luma" in f["detail"] for f in rep["findings"] if f["dim"] == "D7"))
    check("D10 ignores code-file rule citations", not any(
        "helper.py" in f["where"] for f in rep["findings"] if f["dim"] == "D10"))
    check("D10 ignores snake_case archive logs", not any(
        "video_log_archive.md" in f["where"] for f in rep["findings"] if f["dim"] == "D10"))
    check("D11 island detected", "D11" in dims)
    check("D12 gate without corpus detected", any(
        f["dim"] == "D12" and "corpus" in f["title"] for f in rep["findings"]))
    check("D12 does not audit corpus as a gate", not d12_gate_selfcert([
        {"rel": "schema_validation_corpus.py", "text": "def run(): return True"}
    ]))
    check("D13 unlanded ruling detected", "D13" in dims)
    check("D7 is CRITICAL", all(
        f["severity"] == "CRITICAL" for f in rep["findings"] if f["dim"] == "D7"))
    check("findings sorted by severity", [SEVERITY_ORDER[f["severity"]]
                                          for f in rep["findings"]]
          == sorted(SEVERITY_ORDER[f["severity"]] for f in rep["findings"]))
    check("report renders", len(format_report(rep)) > 200)
    check("report is json-serializable", bool(json.dumps(rep["findings"])))


def _selftest_clean_and_scope(check):
    # 反向對照：乾淨專案不得亂報（誤殺比漏抓貴 — M114 rule 1）
    tmp2 = tempfile.mkdtemp(prefix="cleanupclean_")
    try:
        p = os.path.join(tmp2, "solo")
        os.makedirs(p)
        with io.open(os.path.join(p, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write("# solo\n\n單一模組，簡短乾淨，沒有重複也沒有壞連結。\n")
        rep2 = scan(tmp2)
        check("clean project produces no findings", not rep2["findings"])
    finally:
        shutil.rmtree(tmp2, ignore_errors=True)

    # 🐛 B1（2026-12-03，只會變嚴）：舊版這裡斷言「舊專案設定檔的 source_roots 會把
    # vendor/ 排除」，等於把靜默縮小範圍當功能。現在範圍只由目標和明確參數決定：
    # 設定檔不准偷排除；要排除 vendored 目錄就明講 `--exclude vendor/**`。
    tmp_scope = tempfile.mkdtemp(prefix="cleanupscope_")
    try:
        os.makedirs(os.path.join(tmp_scope, "core"))
        os.makedirs(os.path.join(tmp_scope, "vendor"))
        with io.open(os.path.join(tmp_scope, "AUTOPILOT_MANIFEST.json"), "w", encoding="utf-8") as f:
            json.dump({"audit": {"source_roots": ["core"]}}, f)
        with io.open(os.path.join(tmp_scope, "core", "README.md"), "w", encoding="utf-8") as f:
            f.write("# core\n")
        with io.open(os.path.join(tmp_scope, "vendor", "README.md"), "w", encoding="utf-8") as f:
            f.write("[broken](./missing.md)\n")
        scoped = scan(tmp_scope)
        check("a config file never silently shrinks scope", any(
            "vendor/README.md" in finding["where"] for finding in scoped["findings"]
        ))
        explicit = scan(tmp_scope, exclude=["vendor/**"])
        check("explicit --exclude removes vendored dir and says so", not any(
            "vendor/README.md" in finding["where"] for finding in explicit["findings"]
        ) and explicit["excluded"] == ["vendor/**"])
    finally:
        shutil.rmtree(tmp_scope, ignore_errors=True)


def _selftest_cp950_subprocess(check):
    # 真 corpus 級回歸（自家 D12 教條）：in-process 全綠 ≠ 當工具跑不炸。
    # v0.4 翻車實錄：selftest 17/17 綠，真掃第一發 UnicodeEncodeError ——
    # findings 含簡體 '户'（户），cp950 stdout 編不出來。這裡把掃描器當
    # **子行程**跑（stdout=pipe，Windows 預設 ANSI code page），fixture 塞
    # 會進 findings 的簡體字，斷言 returncode 0。
    tmp3 = tempfile.mkdtemp(prefix="cleanupcp950_")
    try:
        p3 = os.path.join(tmp3, "gamma")
        os.makedirs(p3)
        with io.open(os.path.join(p3, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write("# gamma\n[用户资料](./缺失的档案.md)\n")
        env = os.environ.copy()
        env.pop("PYTHONIOENCODING", None)   # 還原「沒人幫忙救」的真實終端
        env.pop("PYTHONUTF8", None)
        proc = subprocess.run(
            [sys.executable, os.path.abspath(cleanup_scan.__file__), tmp3],
            capture_output=True, env=env, timeout=60)
        check("subprocess survives cp950 console (real-corpus)",
              proc.returncode == 0)
    finally:
        shutil.rmtree(tmp3, ignore_errors=True)


def run():
    failed = []

    def check(name, cond):
        print("[%s] %s" % ("PASS" if cond else "FAIL", name))
        if not cond:
            failed.append(name)

    _selftest_fixture_project(check)
    _selftest_clean_and_scope(check)
    _selftest_cp950_subprocess(check)
    print("-" * 62)
    if failed:
        print("SELFTEST RED: %d failed" % len(failed))
        for f in failed:
            print("  - " + f)
        return 1
    print("SELFTEST GREEN: all checks passed")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    raise SystemExit(run())
