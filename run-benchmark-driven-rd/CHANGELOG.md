# Changelog — run-benchmark-driven-rd


## 2026-12-03 — 首席工程師四條列為最高權威

- SKILL.md 最上面新增「SpaceX 首席工程師四條」權威表（R&D 版的必跑與過關標準），細節共用 Cleanup 的 `references/spacex-authority.md`；跟其他規則衝突時照它。
- 新增硬規則：先做最便宜的實驗／樣張再寫程式、每輪附分數、連 2 輪沒升 1 分就停、每輪有預算；檢查只准變嚴。
- Contract 與路由壓縮改寫（意思不變），SKILL.md 仍在原本 4,000 bytes／1,000 tokens 預算內。
- 另一端的副本改由 Cleanup `scripts/skill_mirror.py --write` 產生（不再用目錄連結，避免順著連結刪到正本）；`scripts/self_test.py` 在有私人同步設定時會檢查副本和正本一致。

## v0.22.0 — scoped reverse analysis and maintainer hardening

Add optional REA discovery and artifact-evidence guidance, a read-only release exposure checker, and typed reverse-analysis routing. The owned Windows JavaScript fixture recovered its static import relationships; native decompilation and resistance to arbitrary reverse engineering remain unmeasured.

Public sync now preflights the complete delta, scans encoded private text and credential candidates, rejects unsafe paths/links and modified managed files, and writes hash ownership. Machine JSON survives non-Unicode consoles. Excluded directory pruning retains the included set; responsibility splits preserve existing CLI entrypoints and strict review behavior.

The included inventory benchmark uses a 4,960-file synthetic warm-cache fixture with 4,800 excluded files and nine interleaved rounds. One Windows run measured 4,405.497 ms → 124.328 ms median (35.434×) for inventory only. This is not a whole-audit speed or game-quality claim.

Sanitized game/3D/visual/state-integrity cards are loaded only for relevant tasks. Single-project art observations remain provisional; raw project notes, target paths, REA output and package caches are excluded.

Learning provenance audit found historical active labels without their immutable experiments in this installation. Rules and original receipt bytes are retained as historical evidence, with current status provisional. The new static-exposure rule includes a sanitized typed record and a bundled replay verifier with hash, traversal, identity and fixture-ledger negative controls.


## 2026-10-11 — cel look and UV stretching (vfx-impact-feel)

- New `rd.vfx.cel`: cel combat effects are crisp flat bands that still glow (erosion fades, masks a few mips down, ink
  edge, soft coloured glow and an HDR hot core); an opaque flat first pass read as paper cut-outs in daylight PG_Town.
  Fire uses a four-step ramp (ink red, body, yellow, white-hot centre); ice and water keep glassy bodies.
- New `rd.vfx.uv-arc`: "stretched" pack meshes had two causes, uneven parametric UVs (re-spaced by arc length in
  headless Blender) and per-part tiling (texels/m along U and V with the runtime scale 10-20x apart).
- The card was tightened to stay inside its route budget (839 of 850 tokens).

## 2026-10-11 — combat VFX attack patterns and mesh kits; trypophobia rule clarified

- `vfx-impact-feel` card: skill sets mix staged launches, continuous strikes and sustained effects with one OnImpact per
  hit (the human called single-hit, contained skills "small moves"); mesh-kit lessons (face crescents to a third-person
  camera, view-projected streaks only side-on, dense masks on wide ring bands become dark discs, re-check the perf lock
  before each step of a background chain); UE 4.27 vector parameters have no RGBA pin.
- `vfx-impact-feel` and `water-foam-lace` cards: the human clarified that the trypophobia trigger is many same-size,
  regularly spaced holes or bubbles, not materials that contain holes; both rules now say so.
- `vfx-impact-feel` card after the PG_Town round and pack update 2: new `rd.vfx.volley` (only the finisher of a
  multi-hit pattern flashes) and `rd.vfx.ground` (floor under the target from a multi sweep: 4.27 single sweeps and rays
  skip the post-filter, so a static dummy returns distance 0); `rd.vfx.events` snaps release ages to whole ms (the float
  world clock differs per frame rate); crack masks one tile per shape; judge darks on a bright plate. The card was
  tightened to stay inside its route budget (843 of 850 tokens).

## 2026-10-10 — character locomotion

- Added the `character-locomotion` card (`rd.character.locomotion` route, budget route `rd-character-locomotion`): author gaits from the rig instead of stock clips, Blender layered-action slot / REST pose / scene-fps export pitfalls, shared elbow hinge, one gait phase rate = speed / blended cycle distance with trapezoidal phase and a ramp-exact follower (30/60/120 fps feet together, probes on every frame grid), impact-scaled landing and acceleration lean, UE 4.27 native proxy Evaluate and Python pitfalls, the review camera look for Unlit NPR characters, Git Bash `/Game/` argument rewriting, scripted 60 Hz drive captures.

## 2026-10-10 — combat VFX impact feel

- Added the `vfx-impact-feel` card (`rd.visual.domains` route, budget route `rd-vfx-impact`): POT resampling instead of padded masks (UV scale 1, single-channel, in-engine crop A/B), equalised tiling noise with about one period per shape (no hole clusters), stepped rim-first erosion that leaves fresh shapes unchanged, hit events from the motion timings polled in the tick (30/60/120 Hz identical), exact effect holds, an idle-skipped post-process screen pass with WCAG flash limits, patch replay that replaces only changed lines (a context write-back reverted a neighbour hunk), UE 4.27 Python property-name and Blueprint-class pitfalls, deterministic 60 Hz stride-1 review captures.
- Card update after the PG_Town review: posterise impact frames from a blurred luminance (per-pixel tones made 2,000+ specks), elongated finish debris instead of rimmed round flakes (they read as rings), vignette finish grade, touch copied sources (copy2 keeps old mtimes and UBT keeps the old DLL), review in the user's game camera (third person, straight behind) against the exact pre-change build.

## 2026-10-10 — town main-city layout, water foam

- Added the `environment-town-layout` card (`rd.visual.domains` route): fresh in-level review captures, continuous street walls framing the hero vista, dressing pattern, snapshot-and-rebuild reversibility, UE 4.27 surface-actor cloning pitfalls, bmesh shell orientation.
- Added the `water-foam-lace` card: never clustered round holes/dots/bubbles (the human rejected Voronoi bubble lace as trypophobia-triggering; rolled back), stylised foam = few large smooth shapes, crisp unresolved foam, shallow-bar density check, narrow crest crown, clamp exp() of signed distances (HDR glow bug), lab A/B with byte-for-byte rollback.

## 2026-10-09 — character secondary motion

- Added the `character-secondary-motion` card (`rd.character.secondary-motion` route): judge visible-mesh sway, not bones; plain follow-the-leader pumps energy (use dynamic FTL); springs with end-of-step goals act on the predicted position; chain model, closed skirt rings, bind-pose colliders, hitch slow-down; same-input 30/60/120 benchmark on one sampling grid; on/off video gates.
- Disk hygiene: when deletion is refused, hand over a human-run allowlist script; Git Bash grep stackdumps.

## 2026-10-09 — toon received shadow

- Added `rd.npr.received-shadow` (character-npr-normals card): Unlit toon masters receive no shadow; own ortho key-light depth capture sampled in the material, face/eyes dropped from orthographic views, stylised hair gap / face offset band / max occluder gap / bilinear disc PCF, each step A/B'd against shadow-off under a front key light.

## 2026-10-08 — character version source, head UV standard, re-UV sharpness

- Added `rd.character.registered-current`: build labs/demos only from the sha-pinned registered character CURRENT through a hash-checked manifest; prune repair history pinned in `current` to CURRENT + one PREVIOUS (human-run, recoverable retirement); start from the latest when the user says so.
- Added `rd.character.head-uv-standard`: head skin = whole front face, back of head, left ear, right ear; ears found as thin lateral flaps by shape diameter (self/adjacent hits skipped), verified by chart render and a synthetic eared-head regression.
- Added `rd.character.uv-transfer-sharpness`: eye/ornament close-up A/B after a source-to-new-UV bake, 4K face/outfit or front emphasis, tight repacking, target-size jittered bake, angle-chart fallback for collapsing hair cards.
- Added `rd.character.blender-batch-pitfalls`: absolute output paths, relative-path remap after save, shape-key ID-property limit, dash-leading argparse values, exit-code/traceback gates, fan splits on rigged meshes.

## 2026-09-04 — security-assessment routing and closure

- Added an explicit security-assessment intent/topic plus six typed capability obligations for scope, coverage, scanner provenance, non-lossy findings, engine admission, and adapter integrity.
- Security-sensitive distributable development routes now plan the full floor automatically, while audit/fallback routes remain read-only and no route grants target-contact authority.
- Completion now invokes Cleanup's live security receipt validator and blocks partial obligation sets, missing receipts, stale target identity, partial coverage, unsafe execution, or open findings.
- Added routing and closure positives plus missing-task, false-success, moving-tag, stale-knowledge/evidence, sensitive-output, scope/egress, isolation, partial-floor, and target-drift negatives.
- Pinned the case-sensitive six-ID floor in profile/capability validation; weakened subsets, case variants, collisions, and updater high/critical routes without `security-assessment` now fail closed.
- Prevent `public`／`parity` completion from self-downgrading through an `audit` or source-only route: both distributable update and security obligations are mandatory at that claim boundary.
- Replace plaintext completion/security target reflection with the shared domain-separated NFC Unicode identity digest, and state the remaining outer signer／attestation trust boundary explicitly.
- Bind the security assessment to the exact routed project root, closure-owned plan/snapshot, live receipt identity, route-input digest, and six role-typed ledger records; sibling decoys and generic-file evidence now block.
- Make completion findings, checked IDs and evaluator/contract metadata non-reflective so attacker-controlled child output cannot become an instruction-shaped gate report.
- Freeze the route-owned six-control denominator and require every authorized target to report all planned/executed cells; shallow generic receipts can no longer become green by omission.
- For public/parity closure, require same-project Cleanup, delivery, build and one release artifact in addition to route/capability/security, then cross-bind delivery and verified build output identities; parity now includes internal and public obligations.
- Clean-room design review was informed by `teddashh/ai-security-scanner` at `fd9194f285f3ffae8236fc7b8b30e1a611fe722a`; no upstream code or schema was copied.

## 2026-09-01 — bounded development-stage disk retirement

- Require system/work-volume checks before large builds and at completed, failed, retry, and handoff checkpoints; safely retire confirmed obsolete generated artifacts when the user has authorized cleanup.
- Add a bounded disk-hygiene route: exact allowlists, fresh identity and activity checks, no-follow ancestor/subtree checks, protected user data/current candidate/rollback, and measured free-space deltas.
- Preserve old failure receipts unchanged and record retired payloads in a new ledger. Recycling or renaming is not reclaimed space; locked or uncertain targets remain reviewable, without killing user programs or bypassing permissions.
- Keep this a scoped development workflow, not a background scheduler or unrestricted deletion permission; local changes do not imply public synchronization.

## 2026-08-30 — default downstream update obligation

- Routed authorized implementation, promotion and completion of distributable Skill/software/game/installer/release targets through secure update checking by default, while leaving audit and source-only work read-only.
- Added a typed update-obligation receipt, updater risk floors, completion capability floors for the local client and public release channel, and deterministic positive/negative routing coverage.
- Updated the R&D Cleanup adapter to accept only provider schemas 1.1/1.2 and preserve schema 1.2 `update_coverage` plus its D11 status without promoting it.
- Kept GitHub publication, signing, persistence, telemetry and deletion outside the inferred authority of target-project development.

## 2026-08-30 — task-aware routing, learning v2, and secure self-update

- Reduced the canonical entrypoint from 5,242 to 913 exact `o200k_base` Tokens and moved task-specific knowledge into bounded, hash-addressed topic cards with explicit legacy fallback.
- Added task-aware Router v2 contracts, route/context receipts, stable critical rule IDs, and a dedicated GitHub secure-self-update intent without turning URLs into execution authority.
- Added immutable experiment records, a locked atomic JSONL view, typed privacy/scope/promotion fields, topic-index validation, reciprocal promotion receipts, and 32-writer no-loss coverage.
- Added provisional single-owner topics for claims, architecture, context/learning, completion/external changes, and side-by-side updater staging, health, rollback, data migration, opt-in persistence, and safe retirement.
- Added a 39-case deterministic Router v2 quality corpus plus five bounded high-risk cards: all cases, critical-rule recall, required-topic recall, precision, fallback, updater risk floors, and the Token target pass; task-aware p50/p95/max are 2,366/4,114/4,528 estimated Tokens, while six route-external assertions remain honestly `NOT_CHECKED`.
- Preserved both former entrypoints and baseline evidence in private `.rd` migration storage; no public sync, GitHub mutation, or release was performed.

## 2026-08-28 — reproducible project-native gates

- Added contract-declared `projectGates` and string-only `evidenceBindings` for architecture checks that shared modules cannot infer.
- Bound generated project routes to the exact project-contract hash so native gates cannot be added by an unreproducible hand edit.
- Preserved evaluator boundaries: project-native evidence supplements an explicit Cleanup `NOT_CHECKED`; it does not rewrite measurement coverage.

## 2026-08-24 — one-source editorial-unit cardinality

- Added one-long-source → N semantic editorial-unit promotion gates. Independent unit truth, distinct editable projects/renders/receipts, compilation-fallback rejection and material recut fingerprints are now required; old Skill/product outputs remain benchmark-only.

## 2026-08-24 — modular project composition

- Added reusable project modules for Skill, web, database, game, software, release, security, media and commerce work.
- Added a hashed project-route gate and `.rd/project.json` initialization contract.
- Kept Cleanup as an independent read-only measurement provider while R&D owns decisions, experiments, capability closure and release mutations.
- Defined a two-tier learning boundary so project evidence compounds without leaking private or project-specific data into shared/public Skills.

## 2026-08-23 — lazy readiness, evaluator ownership and config scope

- Desktop probes now tolerate a missing initial `document.body` and wait for route-specific lazy landmarks before judging onboarding or decision density.
- Security evaluators follow extracted responsibility modules instead of remaining pinned to a historical entry filename, with negative-fixture replay required after scope changes.
- Repository cleanup uses the target's own audit config and treats generated-dependency inventory explosions as measurement failures.

## 2026-08-23 — isolated desktop controller and readiness semantics

- Desktop journeys now isolate both product state and WebView／browser user-data state without touching the operator's running app.
- Lazy onboarding and workspace transitions wait on bounded interactive predicates; localized copy and fixed sleeps are no longer promotion selectors.
- Beginner-density gates separately cap enabled decisions and disabled workflow signposts, with negative controls for both failure modes.

## 2026-08-23 — durable drag import and semantic edge trim

- Whole-window desktop drop now needs to converge with picker import on durable native paths, media probing, cache, canvas inference and editable Timeline insertion; a browser object URL or decorative overlay is diagnostic only.
- Edge-trim evidence now freezes the opposite edge, frame alignment, one-frame minimum and a single Undo commit.
- Beginner discovery explicitly covers drag-over feedback and unsupported-format messaging.

## 2026-08-23 — beginner findability and packaging authorization gate

- Fresh-profile promotion now separates hidden component presence from the user's ability to find onboarding, automatic editing, material previews and effect／caption preview entries.
- First-run guidance must support complete, skip and permanent reopen paths; automatic editing exposes prerequisites and the next action in-product.
- An explicit development-first／no-package instruction now stops before installer construction and keeps delivery obligations open until the user's acceptance signal.

## 2026-08-23 — semantic Timeline and source-geometry gates

- Timeline promotion now includes hard negative drop regions and forbids source-lane fallback from committing time movement after an invalid vertical drop.
- Ripple-delete evidence measures exact synchronized gap closure and one-step full-graph Undo, not merely clip count reduction.
- First-source portrait／landscape／square inference now runs through the delivered import adapter with decoded metadata, starter replacement, persisted resolution and output-geometry evidence.

## 2026-08-23 — isolated repeat-run delivery gate

- Delivered desktop journeys now use per-run recovery／batch／update／remote state roots and must pass twice without inheriting prior Autosave prompts, queued work or device credentials.
- CDP／WebDriver pending commands are connection-owned; a timed-out socket cannot cascade failure into a newly established controller session.
- Promotion separates controller availability from product responsiveness through independent UI／service probes before assigning the failure class.

## 2026-08-23 — continuous pointer stream and nested-runner closure

- Delivered Timeline promotion now requires real press／multi-move／release continuity, all sampled visible updates, one release-time canonical commit, single-step Undo, Redo and durable Autosave/reopen.
- Separates transient compositor transforms from canonical EditGraph mutation and forbids native-language rewrites as a substitute for fixing missing UI events.
- Nested runners now preserve the primary child failure, await the owned process tree, report cleanup only as secondary evidence, and bound retry loops by wall-clock deadlines with per-stage attribution.
- Raw main, compressed, CSS and lazy-chunk bundle budgets are independent exact gates; small byte overruns cannot be promoted by widening the threshold.

## 2026-08-23 — cold extracted-runtime delivered gate

- Cold extraction is now a distinct delivered state: keep the editor observable while OS security scanning, runtime startup and first library indexing are pending.
- Split unrelated backend work into separately timed stages; one giant awaited CDP／WebDriver promise cannot classify product versus controller failure.
- Promotion retains UI heartbeats and controller misses, then asserts durable project／Autosave／artifact postconditions rather than racing on transient shared status copy.

## 2026-08-22 — non-blocking desktop background-job promotion gate

- Long native IPC work now needs immediate queued acknowledgement plus bounded polling/event completion instead of holding the WebView request open.
- Promotion injects a slow backend and measures concurrent editor input responsiveness, terminal settlement, duplicate coalescing and stale-result isolation.
- Backend success is insufficient if a second UI/CDP probe cannot run while the job is pending.
- Synthetic `beforeunload` dispatch is no longer valid delivered-lifecycle evidence; deterministic guard units and real navigation/native-dialog acceptance are separated to prevent flaky WebView destruction.

## 2026-08-22 — permanent QR device-binding gate

- Defined scan-once pairing as a short-lived QR bootstrap exchanged for a revocable per-device credential, with hash-only host persistence.
- Promotion now restarts the service/app, reconnects without QR, distinguishes stop from revoke, rejects the old credential after exact-device revocation and scans retained evidence for plaintext secrets.
- Stable origin/port, owned HTTPS, browser storage eviction and lost-device recovery remain separate availability obligations.

## 2026-08-22 — professional Timeline, font, color and director-console gates

- Added isolated Timeline metrics for viewport queries, materialized nodes, real input-to-visible-state, Undo/Redo, continuous interaction and large-project recovery; planner microbenchmarks no longer close UI fluidity.
- Added closed-world bundled-font delivery plus actual renderer-selection evidence and non-recursive-directory/system-fallback negatives.
- Split primary color implementation, decoded-output correctness, HDR delivery and calibrated-display parity, with unknown-Log and duplicate-look controls.
- Split persisted director review readiness from authenticated human approval, live multi-user collaboration and control-room operation.

## 2026-08-22 — batch fan-out and editable re-entry gates

- Added closed-world N-source/group → N-job → N-editable-project → N-render → N-receipt cardinality evidence.
- Delivery promotion now requires partial-failure continuation, job-local retry, durable interrupted-job recovery, source byte preservation and normal-editor re-entry.
- Multi-import, concatenation and loops around a single-item unit test no longer close batch-product claims.
- Added negative controls for unsafe/shared output paths, fake human approval and unintended mutation of published artifacts.

## 2026-08-22 — model／reasoning and Markdown／JSON gates

- Added a closed-world provider × model × reasoning × task-class matrix; official positioning remains a routing hypothesis until same-provenance evaluation closes each cell.
- Separated bounded Markdown semantic routing from versioned JSON execution truth and required both identities in receipts.
- Added negative controls for model-identity bypass, false measured cells, Markdown-only execution and cross-provenance comparisons.
- Requires a second semantic pass for critical editorial work and one bounded repair before human escalation, preventing silent quality loss and unbounded Token retries.

## 2026-08-22 — runtime-floor harness replay

- Harnesses that rely on runtime-gated built-ins must run under the exact declared interpreter floor, not whichever runtime a shell wrapper selects.
- An older-runtime failure is preserved as a measurement-launch failure and replayed identically under the compliant interpreter; it neither fails the product nor proves older-runtime compatibility.

## 2026-08-22 — current-schema and editorial-semantic closure

- `claim_matrix_gate.py` now optionally binds current versus legacy adapter schemas and rejects legacy-only flows as current integration.
- Cross-system plans must carry the semantic families required by the product promise; successful generic commands are insufficient evidence.
- Research observations and inferences remain separate hypotheses until outcome/holdout evidence promotes them.
- Free community distribution retains rights and security obligations even when no money changes hands.

## 2026-08-22 — cross-system and market claim matrix

- Added `claim_matrix_gate.py` to separate measurement-instrument validity from actual claim closure across closed-world flow stages and competitor×surface cells.
- Mutable Skill-to-product integration now requires a bounded versioned plan carrying invocation revision/hash; copying private Skill text or full memory into a shipped product is neither freshness nor integration proof.
- Component presence, tool listings, installer membership, architecture, synthetic fixtures and zero measured cells cannot close end-to-end or market-leadership claims.

## 2026-08-22 — evaluator CLI target-identity closure

- Evaluator option values can no longer be treated as positional roots; promotion must replay implicit and explicit target argument orderings and assert the persisted report's resolved target identity.
- A written evidence file or zero exit is diagnostic only when the evaluator may have audited the output path instead of the intended repository.
- Adds wrapper-level argv calibration: transpiler CLIs may consume evaluator flags, so promotion retains effective child argv and uses a direct pinned-runtime loader or verified separator when necessary.

## 2026-08-22 — mixed-language architecture and hotspot closure

- Cleanup's explicit cross-language `NOT_CHECKED` result now remains visible while a separately identified product-native TypeScript／Rust graph／cycle／boundary gate supplies the missing measurement.
- Completion contracts may select only actually measured Cleanup dimensions, but must independently require the native architecture gate; one evaluator cannot silently overwrite another's boundary.
- Long-file closure now requires responsibility extraction with unchanged thresholds plus typecheck, tests, native architecture and delivered-journey replay; threshold-only greenwashing invalidates promotion.

## 2026-08-22 — security and anti-unpack promotion gates

- Added a threat-model route for desktop shells, local agents, Remote control, updaters, restricted packs and public signing.
- Reframes anti-unpack as falsifiable payload hygiene／integrity／authorization properties; obfuscation and embedded keys cannot close a security claim.
- Requires actual delivered-artifact scanning, closed-world native payload, PE exploit mitigations, release-only runtime ownership, MCP realpath fixtures and Remote Origin／hashed-CSP／rate-limit negatives.
- Separates internal owner-only resources from signed public packages and keeps signing, channel ownership, rights provenance, notarization and real-device acceptance as external obligations.
- Security-policy changes now require both rejected attack probes and a successful authorized delivered journey; nested runners must retain bounded diagnostics instead of reporting only a child exit code.
- Build-toolchain promotion now requires a manifest-bound runtime receipt from the process that actually performs compile／bundle steps, closing Windows wrapper and later-collector `process.version` false provenance.

## 2026-08-22 — motion-tracking and lazy-media delivery closure

- Motion-tracking promotion now separates deterministic pipeline proof from comparative product quality: retain normalized ground truth, IoU／drift／lost status, occlusion recovery, correction time and renderer binding; synthetic motion cannot close a real-footage AE／CapCut-equivalence claim.
- Tracking outputs must preserve confidence and explicit lost states, permit measured manual correction, and materially affect the decoded final render rather than only a preview overlay.
- Automatic music evidence now requires actual library membership／decode, selection metadata, full-duration coverage, crossfade and decoded voice-versus-music ducking; a UI song count is diagnostic only.
- Delivery gates now activate claim-critical lazy chunks from the extracted product and verify restricted resource-pack bytes plus fail-closed redistribution metadata without confusing internal delivery with public release readiness.

## 2026-08-22 — private product-reference boundary

- Generated-commerce acceptance now treats public ads and supplier/reference originals as different trust zones.
- Promotion requires public API source-field omission, legacy source URL `404`, unauthorized operator-source `401／403`, authorized media readback, private caching and import/deployment boundary preservation.
- Clarifies that removing public exposure does not itself grant model-input or commercial usage rights.

## 2026-08-22 — launcher-integrity evidence

- Added `command_execution_gate.py` to resolve and hash the real executable, launch without a shell, retain child exit/output identities and require explicit success markers.
- Added calibrated missing-executable, non-zero-exit and absent-marker negatives so PowerShell command-not-found plus stale `$LASTEXITCODE` cannot become a false promotion.
- Preserves alias-sensitive invocation paths while separately hashing the physical target, so Rustup `cargo` proxies and similar symlink launchers keep their `argv[0]` semantics.
- Rejects Windows shell wrappers as shell-free evidence and requires the exact interpreter/runtime, preventing `npm.cmd` from silently running under an out-of-policy sibling Node.
- Promotion commands now treat launch, timeout and wrapper-only success as measurement failures; retained argv must not contain secrets.

## 2026-08-22 — executable invocation revision closure

- Added `invocation_revision_gate.py` to capture and verify the current canonical Cleanup and R&D Skill trees on every invocation without waiting for unrelated sessions.
- Cleanup adapter contract `1.2` now freezes full provider and adapter revisions; any routed reference, script, config or instruction drift forces recapture.
- Added calibrated two-pass instability and changed/added/removed revision controls and wired them into both Skill self-tests and regression coverage.
- Split revision discovery and CLI orchestration from `run_cleanup_gate.py`; the adapter hash covers both modules and strict Cleanup closure no longer carries an oversized-file or oversized-main REVIEW.
- Project/worktree copies remain non-authoritative until their changes land in the active private Skill tree.
- Explicit provider overrides must resolve to the same active private Cleanup tree, and malformed or partial saved revision identities now measurement-block.
- Invocation `verify --quiet` now suppresses output at the wrapper boundary without violating the provider's evidence-retention contract, with a calibrated CLI replay.
- Web acceptance can now persist a quiet machine gate report for hash-locked completion closure; collector input can no longer be mistaken for evaluator output.

## 2026-08-22 — multi-session latest-version completion closure

- Added `completion_closure_gate.py` to bind fresh strict Cleanup promotions, delivery, capability obligations, live build receipts, exact artifacts and JSON evidence into one closed-world final decision.
- Added calibrated negatives for missing/duplicate checks, unsafe paths, stale artifacts, stale or non-strict Cleanup, blocked delivery/capabilities/receipts, evidence assertion drift and product-version drift.
- Declared the active private Skill tree canonical and public copies one-way mirrors; every invocation must re-read current instructions instead of using conversation summaries or cached hashes.
- Concurrent Skill changes now invalidate downstream completion evidence and require latest-version self-test, promotion recapture and closure replay.

## 2026-08-22 — live web acceptance and asset-set calibration

- Added schema-v2 Web/Commerce acceptance with live collector implementation, raw browser evidence and evidence-inventory hashes.
- Replaced declared-only negative controls with 16 replayed task-shaped reports covering provenance, tasks, overflow, controls, console, paint, overlay geometry, stacking, focus, scroll, modal semantics and compact input zoom.
- Added stale evidence, traversal, missing-control and fake-positive controls to both helper self-tests and the task-shaped regression corpus.
- Aligned private/public sync previews with Cleanup's UTF-8 BOM and LF／CRLF normalization policy.
- Integrated Cleanup's closed-world generated/source artifact-set assertions; both evaluator identities change and promotion evidence must be recaptured.
- Fixed nested `.rd` capability ledgers to resolve file evidence from the product root and Electron display names from `build.productName`; added an executable nested-root regression fixture.
- Resolve completion capability evidence from the explicit package's product root rather than the outer evidence workspace; the regression fixture blocks either `.rd/.rd` or workspace-root drift.

## 2026-08-22 — completion, media and evidence-freshness closure

- Added strict `--review-policy block` for explicit full-completion and release closure.
- Cleanup promotion capture now performs an immediate second audit and rejects self-referential evidence output.
- Added `verify_cleanup_evidence.py` to detect evaluator/config/adapter drift and post-promotion file mutations.
- Added regression fixtures for unresolved REVIEW, self-referential output, fresh evidence and one-byte stale evidence.
- Added decoded media-artifact gates covering actual codecs, dimensions/cadence, final-tail motion, audio levels, canonical PCM identity, packaged/background/full-duration scenarios and temp hygiene.
- Split capability validation and external-change fixtures to clear the skill's own responsibility hotspots.

## 2026-08-22 — actual-delivery promotion gate

- Added an executable delivery contract gate that distinguishes build artifacts from authoritative delivered artifacts.
- Added live hash checks for evaluator reports, delivery envelopes, and build artifacts.
- Added closed-world payload, build-receipt, raw-byte versus semantic identity, canonical-build wiring, embedded metadata, runtime journey, and negative-control requirements.
- Added task-shaped regression fixtures for orphan payloads, stale envelopes, missing controls, identity-mode conflation, manual-only gates, and harmless JSON key reordering.
- Performance promotion remains serialized when workloads share constrained CPU, GPU, disk, model-loading, or packaging resources.
