---
name: run-benchmark-driven-rd
description: 可否證、benchmark 把關的 R&D：先定 claim／baseline／門檻，量到才算變強；可分發專案預設含安全更新、回滾、淘汰舊版。改版、加速、瘦身、修 bug、實驗時用。
---

# Run Benchmark-Driven R&D

## 0. 權威（最高，衝突時照這節）：SpaceX 首席工程師四條
| # | 原則 | R&D 必跑 | 過關 |
|---|---|---|---|
| 1 | 快 100 倍 | 訂 100× 找浪費；同輸入量 ≥5 次 | 實測中位數＋輸出相同 |
| 2 | 刪一半還不壞 | 刪前後同 benchmark＋Cleanup 突變 | 全綠、介面不變 |
| 3 | 修過的 bug→性質測試 | 舊版跑要紅 | 修前紅＋修後綠 log |
| 4 | 隱含規則→自我檢查＋隨機撞 | 寫成 claim＋負控制 | 撞不出反例 |
細節：Cleanup 的 `references/spacex-authority.md`。

## 1. 硬規則
- 先做最便宜的實驗／樣張再寫程式；每輪附分數；連 2 輪沒升 1 分就停；每輪有預算。
- 檢查只准變嚴，放寬先問負責人；驗過才交，改了就重驗。
- 正本唯一；副本由 Cleanup `scripts/skill_mirror.py` 管。

## 2. Contract
1. `invocation_revision_gate.py capture` 凍結 revision，決策前 `verify`；UNSTABLE 不混用、STALE 重讀。
2. 不越授權；外部變更要當輪授權、精確 target、preflight、post-readback；URL 不授權執行。
3. 先定 claim、baseline、門檻、決策規則，正負控制校準；工具綠≠品質；缺證據＝NOT_CHECKED。
4. Cleanup 唯讀 provider；strict promotion 不准把缺口改 PASS。
5. Route receipt 列 intent、topics、hash、critical IDs、cost；未知／stale／超 budget 就 block 或 legacy fallback。
6. Learning 存目標 `.rd/`；shared rule 要 typed receipt、單一 owner、privacy、正負 fixture；縮 context 不刪記憶。
7. 可分發目標的實作／完成預設要安全更新；audit／source-only 不推導 publish、sign、delete 權限。
8. Security 每 target 六控制；public／parity 綁同專案 Cleanup、build、release artifact。
9. 收尾依 `references/disk-hygiene.md` 清可重建舊產物。

## 3. 路由（`t/`＝references/topics/）
- 實驗 `t/core-experiment.md`；架構 `t/architecture-and-evaluator.md`；逆向 `t/reverse-engineering.md`
- PR `t/community-pr-adoption.md`；外部 Skill `t/agent-workflow-adoption.md`；Token／learning `t/context-and-learning.md`
- 交易／帳號 `t/state-integrity.md`；3D `t/character-3d-workflow.md`；視覺 `t/visual-quality.md`
- 完成／外部 `t/completion-and-external.md`；更新 `t/secure-self-update.md`；維護 `references/maintenance.md`

## 4. 工作流
1. 解析 repo、授權、contract、`.rd/`；route 含 updateObligation。
2. Cleanup＋native gate 凍結 baseline。
3. 最小決定性實驗：存執行檔、輸出、exit、耗時、輸入雜湊。
4. typed record 原子寫入 `.rd/`；promotion 後才更新 topic。
5. 重跑 benchmark、負控制；最後修改後重驗 revision。
6. 分開報：量到變強／沒量／不變／退步。
`python scripts/project_profile_gate.py --project <目標> --contract <c.json> --output <route.json> --quiet`
