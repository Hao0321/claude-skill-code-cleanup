# Changelog

## v0.25.0 — chief-engineer authority, property tests and single canonical copy

Both entrypoints now open with a top-priority authority section adapted from a "SpaceX chief engineer" principles list: make it 100× faster, delete half the code without breaking it, turn every fixed bug into a property test, and find implicit rules and prove them (here: runtime self-checks plus large randomized input). Each principle maps to a required command and an acceptance criterion; the full text lives in `code-cleanup-helper/references/spacex-authority.md`. Entry files were rewritten to stay within the existing exact-token budgets; no budget was raised.

Re-add the semantic-layer scanner `cleanup_scan.py` (D1–D13) and fix five defects, each with a seeded property test that fails against the previous scanner: (1) a parent-directory project manifest silently narrowed the scan scope; (2) file collection stopped at 400 files and duplication/link/rule-drift findings were capped at 20/30/15 without saying so — truncation is now a HIGH finding and `--max-files 0` removes the cap; (3) percent-encoded links were reported broken; (4) links differing only in letter case passed on case-insensitive filesystems; (5) a NUL byte in a `.py` file aborted the whole scan. The CLI now uses argparse and adds `--strict` and explicit `--exclude`. Its example self-test moved verbatim to `cleanup_scan_selftest.py` (identical 32-check output) to satisfy the repository's own file/function length gates without an exception.

Add `skill_mirror.py` for keeping one canonical Skill and generated copies: it detects edited, added or missing copy files and unsynced canonical changes, refuses to overwrite local edits unless they are quarantined first, and refuses to write through directory links. Add `mutation_check.py`, which removes each fix on a temporary copy and requires the tests to fail; all 13 mutants are killed. These checks validate the Skills' own tooling, not downstream product quality.

## v0.24.0 — bounded context lifecycle

Add a source-read-only context intake helper for startup catalogs, explicit task-selected routes and cold resume. Reuse the existing context-budget manifests, retain critical entries, deduplicate shared files, and count complete emitted text with exact `o200k_base` plus an aggregate ceiling. Reject unknown/ambiguous selections, private/link/traversal paths, source drift and budget overflow; unavailable tokenization stays NOT_CHECKED. Compact console summaries avoid dumping full audit receipts by default, and fresh local receipts cannot overwrite existing files.

Calibrate lifecycle, deduplication, invalid inputs, source drift, unavailable measurement, CLI errors and competing receipt writers with owned fixtures. Preserve all 280 existing rule records and both entrypoint files; add two provisional context-intake rules. Slim the R&D context card to retain the existing router budget rather than increasing the ceiling. Replay the unchanged historical calibration before rebinding its current index receipt.

This is workflow guidance and an explicit selection tool, not a host startup hook or an exemption from required instructions. It changes no host configuration, imports no raw transcript and claims no measured billing/cache savings or general agent-quality improvement.

## v0.23.0 — bounded agent-workflow adoption

Add two original, demand-loaded cards informed by Lauren Tan's MIT pstack at fixed commit `4382e687a50b8d2c5ce4d141d001186589cff8d5`. Distinguish original/port provenance and effective instruction/hook/helper authority, including omitted-argument transcript scope. Require real project entry points, durable proof, defect replay and structural correction rather than prose-only prevention claims. No upstream runtime, automatic tool approvals, model defaults or external-write authority is imported.

Slim entrypoints and new cards without removing their nine rule IDs, existing rules, private history or lowering context limits. New rules remain provisional; bounded mechanism checks do not establish general agent-quality gains. Rebind the current learning receipt after replaying its existing controls; immutable experiments remain unchanged.

Expand the existing six-platform/runtime CI matrix to include R&D self-tests, integration and router corpora, bundled learning replay and exact context budgets. Publishing this guidance does not install a background updater or grant permission to mutate users' projects.

## v0.22.1 — exposure coverage and publication freshness

Fix false-clean results for UTF-16 POSIX private paths, indexed source maps and opaque ZIP envelopes. Bound recursive map traversal, reject ambiguous duplicate keys, and retain unknown external sections and compressed contents as NOT_CHECKED. Credential scanning uses overlapping windows and skips duplicate decoding when no NUL bytes exist; near-miss and window-boundary controls preserve redaction and calibrated matches.

Public sync freezes selected source membership as well as file hashes. New files invalidate an existing plan; root/ancestor links are rejected before resolution. Empty selections require explicit `--allow-empty` retirement, while exact ownership and public-only files stay protected. Correct the documentation: read-only sync comparison may normalize line endings; publication always preserves exact source bytes.

Bundled R&D learning replay runs current owned calibration in `python -I`, with seven code/fixture hashes and interpreter-executable identity. Bounded, unique source declarations, import isolation, tampered attestations and final document freshness have regression controls. Unchanged topic-index rebuilds preserve exact receipt-bound bytes; real topic edits still invalidate the old identity. Original experiments and historical/provisional labels are preserved; current calibration is separate from product security evidence.

On one Windows / Python 3.10.6 machine, a frozen 8,388,600-byte clean payload and five interleaved rounds measured `inspect_file` additional traced Python allocations: median 16,778,851 → 209,517 bytes (98.75% lower); median elapsed 1.7330 → 0.9485 seconds (45.27% lower). Input-buffer memory is excluded; this is not process RSS, native runtime performance or whole-audit throughput. Baseline is the v0.22.0 checker at commit `e0f4d42ffb35458b695840fa1732a9310827529d`; owned candidate, clean and boundary outputs were compared before measurement. Threshold, evaluator/fixture/runtime hashes and raw rounds are retained privately.

## v0.22.0 — scoped reverse analysis and maintainer hardening

Introduced optional REA analysis, bounded static-exposure checks, privacy/ownership-safe publication, pruned inventory, UTF-8 machine reports and demand-loaded specialist cards. Historical learning without retrievable experiments remains provisional.

Full behavior, benchmark inputs/results, limitations and learning provenance are retained in the [Cleanup history](code-cleanup-helper/CHANGELOG.md) and [R&D history](run-benchmark-driven-rd/CHANGELOG.md). This index replaces duplicated paragraphs, not those original records; inventory speed measurements are not whole-audit or game-quality claims.


## Unreleased — 2026-09-04

- Added a read-only, fail-closed security-assessment receipt contract to Cleanup, including immutable target snapshots, exact authorization and coverage, scanner／rules／adapter identity, bounded execution provenance, non-lossy findings and calibrated negative controls.
- Added R&D routing and completion obligations for security-sensitive distributable work; public／parity claims now require the complete six-control security floor plus same-project delivery, build and release evidence.
- Hardened identity, path, JSON, network-destination and task-status handling so stale, partial, reflected, moving-tag or false-success evidence cannot become a green promotion signal.
- Added bounded disk-hygiene guidance for generated artifacts without granting background cleanup or blanket deletion authority.
- The security design was informed by [`teddashh/ai-security-scanner`](https://github.com/teddashh/ai-security-scanner) at fixed revision `fd9194f285f3ffae8236fc7b8b30e1a611fe722a`; this repository uses a clean-room implementation and copies no upstream code or schema.

## v0.21.0 — 2026-08-31

- Added default downstream update coverage to every Cleanup audit and typed safe-update obligations to authorized distributable-project R&D.
- Added side-by-side update, rollback, retirement, source-identity and user-control rules without turning development permission into publication or background-execution permission.
- Added task-aware Router v2, bounded topic cards, exact context-budget gates, typed learning records and topic-index validation.
- Expanded route and integration regression coverage, including update capability omission and conservative Git-origin isolation.
- Documented Python/tokenizer dependencies, sibling Skill installation and safe upgrade boundaries; removed a historical private absolute path from the public payload.

## v0.20.0 — 2026-08-24

- Added privacy-blocking, managed-manifest public sync.
- Added capability, claim, delivery, completion, model-context, security and external-change gates across Cleanup＋R&D.
- Added fresh evaluator／adapter revision binding and negative regression corpus coverage.
- Added composable project profiles and a hashed route gate for Skill, web, database, game, software and cross-cutting release modules.
- Removed the stale legacy semantic scanner from the current public tree; `scripts/audit.py` is the canonical Cleanup entry point.

## v0.19.0 — 2026-08-22

- Added closed-world batch fan-out, editable re-entry and durable receipt obligations.

## v0.18.0 — 2026-08-22

- Added model／reasoning provenance and Markdown／JSON execution contracts.

## v0.6.0 — 2026-08-13

- Added calibrated Python dependency graphs, required edges, strict promotion integration and public sync.
