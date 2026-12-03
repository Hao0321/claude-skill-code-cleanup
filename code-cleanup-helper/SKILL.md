---
name: code-cleanup-helper
description: 唯讀技術債／架構／repo／release／Skill 稽核（sync、資安、Token、更新回滾）＋R&D 量測提供者。清理 code、找重複、模組化、audit repo、私公版 diff、規則漂移、gate 可不可信時用。
---

# Code Cleanup Helper

## 0. 權威（最高，衝突時照這節）：SpaceX 首席工程師四條
| # | 原則 | 必跑 | 過關 |
|---|---|---|---|
| 1 | 快 100 倍 | 改前改後同輸入量 ≥5 次 | 實測秒數＋輸出相同 |
| 2 | 刪一半還不壞 | 刪前後 `self_test.py`＋`mutation_check.py` | 全綠、介面不變、附行數 |
| 3 | 修過的 bug→性質測試 | `*_regression.py --impl <舊版>` | 修前紅＋突變 KILLED |
| 4 | 隱含規則→自我檢查＋隨機撞 | 不成立就失敗，數百案 | 撞不出反例 |
細節 `references/spacex-authority.md`；私人規則 `references/owner-rules.private.md`（有才讀）。

## 1. 開發硬規則
- 檢查只准變嚴；放寬、刪斷言、加例外先問負責人。
- 驗過才交，改了就重驗；看得到的品質先樣張盲評。
- 正本唯一；副本用 `scripts/skill_mirror.py --write` 產生、`--check` 要綠。

## 2. Contract
1. 開始 `check_skill_revision.py capture`、結束 `verify`；UNSTABLE 不混用、STALE 重讀重驗。
2. 唯讀；診斷先報告；不自行外部／破壞性變更。
3. FAIL＝已證明、REVIEW＝人判、NOT_CHECKED＝沒量；沒量不准寫 PASS。
4. 外部檢查留子程序身分、exit、成功標記；父 shell 0 不算數。
5. 修後重跑；報告綁 revision／config／route＋JSON。
6. 只提供量測；改動、promotion、完成歸 R&D。
7. Security v2 每 target 六控制全覆蓋。
8. 收尾查磁碟（`r/disk-hygiene.md`）。

## 3. 路由（`r/`＝references/、`t/`＝references/topics/；跨類就合讀）
- 重複／命名／架構／長函式 `r/mode-a.md`；sync／release／link／drift `r/mode-b.md`
- config／例外／JSON／資產 `r/config-and-report.md`；R&D baseline／promotion `r/rd-integration.md`
- 完整收尾 `r/capability-obligations.md`；build／installer `r/build-receipt-audit.md`
- 資安／交易／帳號 `r/security-and-release-hygiene.md`＋`r/security-assessment-contract.md`
- model／Token `r/model-context-contract-audit.md`＋`t/context-routing-and-memory.md`
- 逆向 `t/reverse-engineering-audit.md`；跨系統 `t/cross-system-core.md`；媒體 `t/media-workstation.md`
- 3D `t/character-3d-audit.md`；視覺 `t/visual-quality-audit.md`；desktop `t/desktop-runtime.md`
- PR `t/community-pr-audit.md`；AI 產品 `t/session-native-ai.md`；外部 Skill `t/agent-workflow-audit.md`
- 更新／回滾 `t/secure-self-update.md`（覆蓋分 managed／check-only／safe-auto／manual／no-origin）
- 維護 `r/maintenance.md`

## 4. 執行
`python scripts/audit.py <目標> --mode all --format json`（CI 加 `--strict`）
`python scripts/cleanup_scan.py <目標> --max-files 0 --strict`
