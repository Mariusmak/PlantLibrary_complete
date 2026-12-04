# FINDING — Design Kit findings list for the next Kit release (2026-12-04)

Written for: the operator's own Design Kit session (runbook `O-8`), and anyone checking what the PlantLibrary program recorded against the Kit.

The operator decided on 2026-12-04 (`Q-C2-455`, operator guide B1) to keep the Design Kit findings as one list and work through them later in his own Kit session. Sessions never change the Kit (CLAUDE.md rule 9).

The list covers every Kit finding the register `rework/REGISTER_operator-questions_2026-10-13.md` records (search "Kit finding"), the `RC-B6-*`, `RC-K4-*`, `RC-B5-*` and `RC-C2-*` ids those rows name, and two recent findings from batch reports:
- `SC1-B09`: the Gallery's C-26…C-28 markup (row 25);
- `SC1-B04` / `Q-C2-131`: the C-29 capture (row 23).

`Q-G-06` is left out, because it concerns the hygiene kit. `RC-B6-14`, `RC-C2-02` and `RC-K4-01` are left out too, because they are not Design Kit defects.

Each state was checked read-only against the Kit's tags and master, with `git --no-optional-locks`.

**Totals: 28 findings, 11 open, 17 fixed, 0 unknown.**

Rows 17 (`RC-B6-18`) and 23 (`RC-C2-03`) are judged open from the source: neither has a changelog entry, and their code is unchanged. Row 26 (`RC-K4-02`) is judged open by reading the `check-literals` source; the check was not run.

## Where the list lives

- Phase C runbook `rework/PROMPTS_phase-c-runbook_2026-12-03.md`:
  - §Q.3, "Kit release from the findings list";
  - §L, row `O-8`, todo until the operator closes it.
- Register row `Q-C2-455`.

## The findings

Kit checked at: v1.0.0 v1.11.0 v1.12.0 (b01d8cc) v1.13.0 (6b822b3) v1.13.1 (bd2e373) v1.14.0..v1.18.0 v1.19.0 (ddee8b5), master 5dacd2e8189192a261b044a8cb2aaf58083ca2a0

| # | Finding | Where | Register id(s) and RC id | State | Evidence |
|---|---|---|---|---|---|
| 1 | The installed run-all.mjs fails the client's own eslint (no-control-regex, no-unused-vars). | anchoring-kit/checks/run-all.mjs (was scripts/design/run-all.mjs:90,:251) | Q-B6a-01; RC-B6-01 | fixed in v1.12.0 | commit bbd7d5c "run-all lint (RC-B6-01)"; KIT_VERSION.md 1.12.0 entry line ~1121 "declared-exclude glob is tokenised" |
| 2 | The web-css emitter writes data-theme selectors as LIGHT/DARK only, so a client using lowercase theme names gets no role variable. | stacks/web-css emitter (emit-stack.mjs, emit-options.json) | Q-B6a-04; RC-B6-02 | fixed in v1.12.0 | commit 372ba8a "web-css themeValues option (RC-B6-02)"; KIT_VERSION.md ~1115 |
| 3 | run-all.mjs without --paths and --out-dir still writes its report into the tracked repo validation/ folder. | anchoring-kit/checks/run-all.mjs:35-37, :215 (defaultOutDir) | RC-B6-03 (asked as Q-K3-02) | open | KIT_VERSION.md ~1133 "Known issues ... RC-B6-03 ... waits on the Kit owner"; run-all.mjs:215 still returns <repo>/validation when no --paths |
| 4 | check-literals --paths refused directories (exit 2). | anchoring-kit/checks/check-literals.mjs (expandDirectory, :157) | Q-B6c-04; RC-B6-04 | fixed in v1.12.0 | commit bbd7d5c "directories in --paths expanded (RC-B6-04)" |
| 5 | The banned-colour check (BAN-02) matches by value, not by group, so a banned value used as PRIMARY[600] passes because the canon also holds it at chart.series_1. | anchoring-kit/checks/check-banned-colors.mjs:73-80 (outOfScopeHolders) | RC-B6-05 (asked as Q-K3-04) | open | KIT_VERSION.md ~1141 "Known issues ... RC-B6-05"; line 995 "stand as at 1.12.0 (Q-K3-04: after R-5)"; no later changelog entry |
| 6 | check-literals does not read named colours (white), Kotlin FontWeight(n), alpha values or bare integers in helper calls (Android census needs Kotlin patterns; ARGB 0xFF aliases were the other half). | anchoring-kit/checks/check-literals.mjs:54-69 (HEX_COLOR / COLOR_RE) | Q-A9A-03; RC-B6-06 | open (ARGB-spelling half fixed earlier) | KIT_VERSION.md ~1145 "Known issues ... RC-B6-06"; line 995 "stand as at 1.12.0"; ARGB spellings fixed by commit 07af7f2 "banned-colors - ARGB spellings and BAN scope honoured" |
| 7 | The allowlist template did not say a banned value cannot be allow-listed (allowlisted banned values still reported). | LITERAL_ALLOWLIST_TEMPLATE.txt | RC-B6-07 (reuse register; named in B6c-2 report, no Q row) | fixed in v1.12.0 | commit 93dac35 "docs - a banned value cannot be allow-listed (RC-B6-07)" |
| 8 | The installer's design-conformance.yml checkout step passes no token, so a private Kit repo gives a red CI job. | anchoring-kit/ci/design-conformance.yml | Q-B5-13; RC-B6-08 | fixed in v1.12.0 | commit bf98a2d "ci - the Kit checkout takes an optional DESIGN_KIT_TOKEN secret (RC-B6-08)" |
| 9 | Kit lockfile pulls fast-uri 3.1.6 (high-severity advisories) via ajv. | package-lock.json | Q-C1-44; RC-B6-09 | fixed in v1.12.0 | commit 167c704 "lockfile fast-uri 3.1.8 (RC-B6-09)"; KIT_VERSION.md ~1130 "npm audit 0" |
| 10 | check-literals exempted every /gallery/ path even when the file was named, so a mockup literal leg was vacuously green. | anchoring-kit/checks/check-literals.mjs:36-41, :149-152 | Q-B6a-16; RC-B6-10 | fixed in v1.12.0 | commit bbd7d5c "named Gallery pages scanned (RC-B6-10)"; GENERATED_PATH_RE now exempts only gallery/index.html, components/, baselines/ |
| 11 | The emitter copied Gallery specimen text into a component contract (C-11 "Keep accessions"). | wizard/emit-configuration.mjs:586, :647 | Q-B6a-17; RC-B6-11 | fixed in v1.12.0 | commit 167c704 (RC-B6-01..11); code comments "(RC-B6-11, 1.12.0)" at b01d8cc; KIT_VERSION.md ~1108. Note: later changelog lines (~456, 487, 842) say the emitted C-23 stub still reads specimen label text, tracked as "stands" for C-23 only |
| 12 | The web-css stack cannot express media breakpoints (CSS @media cannot read custom properties); no @custom-media or documented mapping. | stacks/web-css emitter | Q-B6a-22; RC-B6-12 | open | grep for "custom-media" over *.mjs and *.md on master finds nothing outside gallery/compare-baselines.mjs's own @media; no RC-B6-12 entry in KIT_VERSION.md |
| 13 | The installed checks read the live Kit checkout, not the pinned Kit ref, so a Kit release turns coverage red before the Configuration adopts it. | anchoring-kit/checks/check-gallery-coverage.mjs | Q-B6a-28, Q-B6a-62; RC-B6-13 | fixed in v1.13.0 | commit eef5957 "check-gallery-coverage - the component set of the pinned Kit version (RC-B6-13)"; KIT_VERSION.md ~976 |
| 14 | Compose emitter wrote SizeButton*FontSize in dp instead of sp. | emit-stack.mjs (compose) | Q-B6b-24; RC-B6-15 | fixed in v1.13.0 | commit d9d4623 "emit-stack compose - type sizes in sp (RC-B6-15)" |
| 15 | check-drift counted a __pycache__ beside generated/tokens.py as drift. | anchoring-kit/checks/check-drift.mjs | Q-B6c-44; RC-B6-16 | fixed in v1.13.0 | commit c0c4cf0 "check-drift skips interpreter caches (RC-B6-16)" |
| 16 | The CI job checks the Kit out at a hand-moved repo variable DESIGN_KIT_REF instead of the pinned tag. | anchoring-kit/ci/design-conformance.yml; checks/kit-ref.mjs | Q-B6a-44 (c); RC-B6-17 | fixed in v1.13.0 | commit 75667c9 "ci - design-conformance checks the Kit out at the pin's ref (RC-B6-17)" |
| 17 | The readiness check reads a checklist's schema comment line as the table header (row 6 passes vacuously with 0 rows); row 2 fails on an impeccable mirror difference. | anchoring-kit/conductor/check-conductor-readiness.mjs:270 (`lines.find(l => /\|/.test(l) && /design_context/i.test(l))`) | Q-B5-21, Q-B6b-27; RC-B6-18 | open | header finder at :270 unchanged (first line with "|" and "design_context", no comment skip); no RC-B6-18 entry in KIT_VERSION.md |
| 18 | Compose emitter emitted only space/radius/size, so border.width.* never reached Tokens.kt. | emit-stack.mjs:321 | Q-B6b-35; RC-B6-19 | fixed in v1.13.0 | commit d9d4623 "the border group reaches Tokens.kt (RC-B6-19)" |
| 19 | run-all --paths directory expansion pulled in git-ignored build/reports lint HTML. | anchoring-kit/checks/check-literals.mjs:44-46, :157 (DIRECTORY_SKIP_NAMES) | Q-B6b-44; RC-B6-20 | fixed in v1.13.0 | commit 05e43ae "a --paths directory skips build output, scratch, git-ignored and declared paths (RC-B6-20)" |
| 20 | check-parity compared every runtime mirror, so a frozen runtime (.codex) read red after each installer run. | anchoring-kit/check-parity.mjs | Q-B6b-65; RC-K4-05 | fixed in v1.19.0 | commit ddee8b5 "Kit 1.19.0 ... a frozen runtime (RC-K4-05)"; KIT_VERSION.md 1.19.0 entry ~line 81 |
| 21 | check-parity's impeccable tree comparison assumes one byte-identical tree, but impeccable 3.8.0 ships per-runtime builds, so it fails on PyApp and AndroidApp. | anchoring-kit/check-parity.mjs:81-98 (compareImpeccableTree) | Q-B5-15; RC-B5-01 (reuse register) | open | compareImpeccableTree still reports "byte-different" for any differing file; 1.19.0 frozen-runtime marker (RC-K4-05) does not add a per-runtime variant allowance |
| 22 | The consumers' CI passes every changed path to run-all --paths, so a push touching planning markdown, tests or vendored skills fails the literal census. | anchoring-kit/ci/design-conformance.yml, checks/run-all.mjs | Q-C2-08; RC-C2-01 | fixed in v1.19.0 | commit ddee8b5; run-all.mjs takes --changed-paths; KIT_VERSION.md 1.19.0 ~line 56 |
| 23 | The Gallery capture of C-29 LIGHT is not deterministic (2-4 pixels differ by +-1 per channel on SVG symbol edges), so a zero-threshold compare-baselines cannot pass. | gallery/capture-baselines.mjs; gallery/GALLERY_GOVERNANCE.md:228 (claims determinism) | Q-C2-131; RC-C2-03 (SC1-B04) | open | no change to gallery/capture-baselines.mjs since commit fefa9e4 (Kit 1.2.0); no determinism entry in KIT_VERSION.md after 1.13.0; GALLERY_GOVERNANCE.md:228 still states exact-match default |
| 24 | check-literals scans a generated, byte-copied gallery/pages/tokens.css (530 literals) as an authored Gallery file, because the generated-path exemption lists only gallery/index.html, components/ and baselines/. | anchoring-kit/checks/check-literals.mjs:36-41 (GENERATED_PATH_RE) | Q-C2-322 (follows RC-B6-10, Kit 1.13.1); no RC id | open | GENERATED_PATH_RE on master has no gallery/pages/ tokens.css entry; no changelog line after 1.12.0 addresses it |
| 25 | The generated Gallery renders the C-26..C-28 examples as a role="listbox" of role="option" items with aria-selected and aria-roledescription="plan"/"area"/"plant"; the Configuration contract now says group plus buttons with aria-pressed. | gallery/components/C-26.html:43-52 (and C-27, C-28) | SC1-B09 evidence (result_SC1-B09_12702379.md line 20); Q-C2-427 context; no RC id | open | grep on master: C-26.html:43 `role="listbox"`, :44-52 `role="option" ... aria-selected="false"`; no KIT_VERSION.md entry changes this |
| 26 | check-literals cannot tell an SVG url(#id) reference from a hex colour. | anchoring-kit/checks/check-literals.mjs:54 (HEX_COLOR) | RC-K4-02 (reuse register only) | open | HEX_COLOR lookbehind `(?<![\w.&])` does not exclude "(" before "#"; no url( handling in the file |
| 27 | examples/anchored-target names Kit 0.7.0, which no tag carries. | examples/anchored-target/CLAUDE.md:13, AGENTS.md:13 | RC-K4-03 (reuse register only) | open | grep shows "Kit: ../.. @ 0.7.0" on master |
| 28 | Gallery fragments C-26, C-29, C-30 reference pattern and glyph ids (pmk-gl-*) defined only in C-28 or C-27, so a page rendering one type alone lacks them. | gallery/components/C-29.html (href="#pmk-gl-bulb" etc.); defined at C-28.html:41 | RC-K4-04 (reuse register only) | open | C-29.html has 0 defs/symbol/pattern elements, C-28.html:41 defines `<symbol id="pmk-gl-bulb">`; no shared-defs fragment on master |
