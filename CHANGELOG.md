# Changelog

Unreleased entries that are not yet collected live in `changelog.d/`, one file per change.

- Fix a nested condition in the AI sighting test that strict Clippy rejected. The assertions and behavior are unchanged.

- Add nine native tests for AI sightings, camera attention and paced inputs. The focused batch passes 14 tests; seven row intents are accepted for a separate status update after the test PR merges.

## Unreleased

- Fix a slow quit from the Linux menu. The launcher lets Unreal prepare global shaders as needed. On a CPU-limited RTX 4060 desktop, Unreal took 0.38 seconds to exit after Quit in the test that previously took 42 seconds. Keep material precaching on and show infantry and buildings alongside their icons on a first visit with an empty graphics cache.

- Prevent a port conflict when a second guest joins on the same computer or Unreal Editor is already open. The Windows and Mac launchers leave the editor’s local MCP server off during play. A packaged Linux host and two Linux guests each accepted 164 World Conquest updates with no rejected updates or resyncs. Native Windows and Mac verification remains open.

- Bring the Blender artwork into the Unreal 5.9 client with the Mac shader fixes. Keep the improved lighting, water and infantry colours. Correct 92 numeric expressions across 14 materials and material functions, including the water shadow and distant uniform shaders. Linux packaging now checks the saved material code for the decimal pairs that break Metal builds.

- Fix close-up infantry selection in clean guest builds and Linux packages. Include the 69 geometry files used across 125 soldier kits and check their hashes and staging during packaging. Select every visible material section in the 40 kit meshes with more than one. Extend the SelectionPose test to catch missing sections. Update the MaterialLook test to check the original linear tints and the brighter uniforms for all four factions.

- Fix two false mesh errors when a headless guest resumed a three-player World Conquest campaign with damaged buildings. Keep remembered buildings in the match state and skip their rendering on clients without graphics.

- Fix a race in the three-player World Conquest victory test. Wait for the host to see the saved campaign before ending the setup match. This keeps a delayed lobby update from being mistaken for the final result.

- Integrate the Blender collection into the Linux package and desktop guest builds through Git LFS. Replace 98 models and include 114 simplified meshes for distant views. Extend the wheel animation test to check all 12 truck, lorry and train variants at both detail levels, and check road edges. Update the ObjectsView test to compare generic scenery against the original game and check that orchard trees clear supply points on Three Crossroads. Strip temporary import paths from 118 meshes and prevent the Blender import from adding them back. Linux packaging checks that every catalogue mesh, animated copy and material made it into the build. Repair the bridge debris material after the lighting import. Linux builds now reject shader failures and single-worker builds compile shaders serially. Check all 165 map previews against the 33 maps that guests actually receive. The original infantry export still has a tangent warning.

- Add the Unreal client, three-player Conquest and World Conquest, the Linux host, redesigned English and Spanish menus, and Windows and Mac guest launchers. Include 1,093 Unreal assets through Git LFS and 33 local map previews. The guest client builds on Linux without the Rust library. Windows and Mac builds remain unverified.

- Mark CMB-39/40/41/64/65/69 ported for their complete selected checks. Producing 39b004f2 passes the five granted simtests, renewed fmt and strict locked core/simtest all-target ci-test Clippy. Carry CMB-64's single PASS at daaa4743 and unchanged complete three-platform main components at 7a7348cb with their original attribution. Preserve the prior zero-ammo CMB-65 failure, all Acceptance cells and seven held owned rows; no runtime, fixture or Source change.

- Apply the two mechanical command-expression wraps from CMB-65's granted S3 format check. Preserve every test input, assertion, fixture and runtime byte; freeze the child before the five selected native checks.

- Prepare a source-only CMB-65 correction using the complete existing ready-fighter capture, ordinary Patrol/Attack command admission and one actual aircraft step before the six held AA calls. Preserve all positive damage/XP/event checks and the zero-ammo failure history. No ammo, HP, type, pose, guard, fixture or status edit; the composed sequence has no new Source capture or native result.

- Record restored combat S2's first native failure at daaa4743: CMB-64 passes, then CMB-65's new explicit fighter mission is refused because its reused continuous-AA fixture starts with zero aircraft ammo. Stop without repair or retry; CMB-39/CMB-69/connected tick/CMB-41 and conditional strict Clippy remain unrun. Renewed fmt passes, all parity cells stay unchanged and the initial fmt diagnostic is retained.

- Apply the four formatting-only changes requested by the granted e80d S2 format check. Preserve all test inputs, assertions, fixtures and runtime behavior. Keep the initial formatting diagnostic; the six exact native checks remain pending on the frozen child.

- Add a source-only CMB-41 witness that buys four real Soviet Conscripts through the existing recorded purchase caller, retains the full native starting roster, and checks actual field/queue population after each paid birth. The original four-squads-count-three check is authored but unrun; no status is changed.

- Prepare the first five restored combat checks: add focused native tower 12/60 vision, enemy/friendly bounty, and MG/flak/fighter Hold Fire witnesses using existing fixture actors and callers. Recover exact main hosted component passes and record every held batch gap. Execution, whole-check review and the private five-row status proposal remain pending; all actual parity cells stay unchanged.

- Add an 800-tick CMB-69 death-trace witness over the existing authentic retirement scene, with eight controls for wrong timing, identity, attribution, missing deaths and duplicates. Reuse the complete connected-tick replay and preserve all original assertions and fixtures. Native execution and parity promotion remain pending.

- Mark MOV-05/06/07/10/12/13 ported from their complete literal road/mud, half-road, timed-slope, together-march, obstructed-corner and border-ray checks. Actual `8d7d892b` passes all six behavior tests plus both real registration guards (8 passed, 0 failed, 363 skipped), final fmt and strict locked core/simtest all-target Clippy. Preserve every Acceptance cell, all other rows, all prior failures and the MOV-04 fuel gap.

- Format only the two new MOV corner and border-ray consumers after retaining their initial fmt-check diagnostics. Preserve all assertions, literals, original inputs and authentic fixtures. The eight selected native checks remain pending.

- Freeze authentic MOV-12 and MOV-13 fixtures after all four Source commands pass at `9102d794`: the unchanged corner callback and canonical companion each complete 61 ticks, and the complete border-ray callback records 244 queries. Both regeneration checks match exact compressed bytes. Native checks and row promotions remain pending; older captures and failures stay unchanged.

- Compare only the MOV companion weather rain assertion as a present finite Number with exact binary64 bits. Preserve the recorded Source value1, all thirteen physical scenes and the prior failed integer-storage-kind comparison. No runtime, fixture, default or parity-status change; new native validation is pending.

- Bind the unrun MOV-12/13 consumers to complete original constructor/action records, exact source-body hashes, explicit return/failure shapes and all 61 corner steps or 244 ray inputs. Record a separate MOV-04 internal fuel-cap ownership proposal with BASE_AUDIT, keeping its reserve consumer and the logistics guard untouched. Freeze pending consumer commands without claiming execution or ported rows.

- Record the actual MOV weather Number storage-kind mismatch and an unapplied, weather-only finite IEEE-bit comparison patch. Keep the Rust assertion, all thirteen captured scenes and every prior failure unchanged; no execution or status promotion occurs.

- Preserve the first MOV native weather-assertion failure at `ec3ccfe3` without repair or retry. Prepare separate MOV-12 and MOV-13 complete original callback recorders and native consumers: a retained-constructor 61-tick obstructed-corner journey and all 244 border-ray queries. Register both tests; Source capture and native execution remain ungranted, and no fixture or status is fabricated.

- Apply the two mechanical rustfmt line wraps in the new MOV together-march assertions after preserving the failed format-check log. No assertion, input, fixture or behavior changes; native validation remains pending.

- Freeze the authentic thirteen-scene MOV terrain/together fixture after Source generation and exact compressed-byte regeneration both pass at `51730145`. Preserve the original map-admission failure and older fixtures in their producing commits. Native validation remains pending; no row status changes.

- Correct the private MOV companion input with one open neutral capture point worth zero MP and VP, preserving native map admission. Add a real Motor Pool tank/AT together march with the original slowest-speed, twenty-tick level-travel and plain-order reset predicates. Source recapture and native checks remain pending; retained failure packets and parity statuses are unchanged.

- Recover MOV companion checkpoint `389ac81141` onto frozen main `379ba4e0` with a normal merge that retains both histories. Preserve both captured fixtures and the actual native map-admission failure. This source-only checkpoint changes no runtime or parity status.

- Mark MAP-04/05/07/117 ported after six exact native checks pass at `7cbfcddd`: three strict original validation-message readers, the full map corpus, complete XL/Hill Assault check and affected BASE replay. Formatting recheck and strict core/simtest all-target Clippy also pass. Retain MAP-97's separate historical debug/release proof, all 140 Acceptance cells and the tested Rust tree; MAP-06/19/100 remain held.

- Apply the single mechanical BASE assertion wrap reported by the first authorized MAP formatting check at `f1928e13`. Preserve every assertion/literal and the failed log; native checks have not started.

- Match the pinned Source validation text for map names, sizes, rows, heights, defenders and Assault clocks without changing admission. Update the single BASE raw-map name-error expectation to the same text, retaining its invalid input and refusal. The three strict message tests, full map corpus, complete Assault check and affected BASE replay have not run; MAP-04/05/07/117 remain held pending Root execution and review.

- Recover the reviewed MAP-97 ported status on frozen main, retaining its original two 120-action native passes at `0b62374461` and unchanged memory source/fixtures. Keep the seven other assigned statuses held pending their complete checks; no execution ran in this successor.

- Prepare exact original validation-message consumers for MAP-04/05/07/117 using the retained map and Assault fixtures. Preserve all existing constructor, raw-route and rejection coverage. Native validation and the bounded validator-message repair remain pending; MAP-06/19/100 remain held.

- Record the authentic LOG-24 causal fixture from pinned Source at `d50860e2`: 10 retained constructor actors, nine commands and 740 full ticks. Generation and exact byte check each pass once. Real enemy arrival closes the network at tick 500; the owner view shows grace 8 and no cut 40 ticks later, then zero supply and cut 240 ticks later. Native qualification and row promotion remain pending under a new grant.

- Add LOG-24 authored-input readiness checks for the actual open Move endpoint and retained building footprints, plus an exclusive partial-failure artifact for the first future Source attempt. Preserve the exact scene, commands, bounds, rate/grace/cut assertions and runtime bytes from `91f9bc12`. Source and native checks remain unrun.

- Draft a LOG-24 network-to-grace/cut witness using retained constructor units, actual stance and Move commands, the real network/convoy methods and owner-recipient rows. Keep its fixture absent until authorized Source recording, preserve the BASE-09 failures and all held BASE callers, and make no LOG-24 status or runtime change. Source, native and format checks are unrun.

- Bind the newly assigned LOG-03 complete initialization check to the existing 708 original-function inputs, actual native reserve producer, seven-model 350-round formula and stable identity test. Preserve the three proved logistics rows and every parity cell while LOG-24 causal qualification and five-row review remain pending. No Source or native job is run by this readback.

- Normally merge the three complete logistics-row proposal onto main `7c9df2d5`, preserving both histories and all incoming MODE-21 G1 files. Correct only delivery-base metadata; all Rust and proof inputs remain exact main, all 55 logistics Acceptance cells stay unchanged, and no Source or native check is rerun.


- Recover the complete ENG-04/13/14/48/66 checks onto frozen main `379ba4e0`, preserving both histories, every incoming row and the authentic four-fixture extensions. The private five-row proposal raises this baseline from 235 to 240 ported rows. Prior six native passes remain attributed to `df9a0cff`; this source-only integration awaits Root's slot and independent actual-head review.
- Compare MODE-21 footprint keys by validated numeric bits, accepting hexadecimal letter-case variants and rejecting duplicate bit-identical keys. Preserve exact value-bit checks and signed-zero distinctions; no player-visible behavior changes.

- Validate finite MODE-21 footprint bits using the existing JSON zero-display rule, while preserving signed-zero mismatches. Check swapped footprint associations on both sides and retain all other negative controls.

- Pair Source and native values in the test-only MODE-21 field dispatcher after the retained strict Clippy argument-count diagnostic, preserving comparison order and every predicate.

- Apply the retained formatter diagnostic to line wrapping in the new MODE-21 footprint comparator and controls, preserving every non-whitespace byte.

- Compare MODE-21 building footprints by complete cell-key membership in the test-only startup observer. Retain all 49 original raw differences, add strict negative controls and leave the separate house-wrapper difference unresolved.

- Propose LOG-04, LOG-10 and LOG-15 as ported from their complete existing price, recovery and transfer component checks. Preserve the original Acceptance cells and LOG-24 causal grace/cut hold. Historical three-platform named passes stay attributed to main `396f6d8a`; this private documentation head has no new execution.

- Mark MODE-05 and MODE-28 ported from their complete existing six-join and four-map XL constructor checks. Both named tests pass on Linux, Windows and macOS in main `396f6d8a` run `38740304188`. Preserve every Acceptance cell, all other MODE rows and generic Assault runner guards. This documentation proposal has no new native execution.

- Mark BASE-15 ported after complete-row ACCEPT: actual HQ purchases, whole-stick reservation/refusal, denied recruitment, delayed delivery, Fighter Cover interception and full reservation release. Source generation/check at `162e7bd7` records 3 scenes, 26 commands and 289 ticks; integrated native `ce3d5026` passes 3 tests (0 failed, 313 skipped), fmt check and strict workspace/all-target Clippy. Preserve the setup-specific population/global-count inequality and all runtime, fixture, test and acceptance bytes.

- Format the new BASE-15 pending-paratrooper replay after its first fmt-check diagnostic. Preserve every literal/assertion token and the authentic fixture; native lifecycle qualification remains pending.

- Record the authentic BASE-15 pending-drop fixture from pinned Source at recorder head `162e7bd7`: 3 retained-constructor scenes, 26 actual commands and 289 complete ticks. Generation and exact regeneration check pass, with no post-constructor random draws. Native replay and complete row eligibility remain pending.

- Draft the complete BASE-15 pending-paratrooper recorder and native replay over retained canonical constructors, real HQ purchases, actual delayed delivery/Fighter Cover interception and released-slot recruitment. Register one test module. The three scenes predict 26 commands and 289 full ticks; no fixture or execution exists yet. Preserve the original cleared-scene population/global-count difference for whole-predicate review. All parity statuses, runtime, guards, old tests and fixtures remain unchanged.


- Normally merge accepted combat `7c017b2c` with fixed main `9e618217`, preserving both histories, all nine accepted combat rows, four incoming vision rows, six incoming NET rows and all source, tests and fixtures. This private source-only union runs zero checks; the earlier five native passes remain evidence for `df39366e`. Final-head review and authorized execution remain pending.

- Mark only CMB-34/35/36/37/81/105/118/119/120 ported after independent exact-`ee03a77a` acceptance and fresh `df39366e` fmt, five unique selected native passes and strict locked workspace/all-target Clippy. Fixed-main count rises from 211 to 220 of 939; all other rows stay unchanged, including held CMB-128. No Source regeneration, runtime, guard, terrain or ABI change. Root final-head review and hosted gates remain pending.

- Wrap one existing combat phase-count assertion to satisfy the integration format check, preserving all tokens, literals and assertions. The failed fmt log belongs to `34ccd823`; the repaired `df39366e` passes fmt and the five selected tests.

- Integrate the nine combat component checks from frozen `ee03a77a` with fixed main `396f6d8a`, preserving both histories, every older fixture case and all incoming tests and rows. Attribute the four Source command successes and five native passes to `ee03a77a`; independent review accepts its nine literal row predicates. The successor `df39366e` passes fmt, the original five selected tests and fresh strict Clippy; the docs child adds only the nine approved ported rows.

- Record Axel's exact aligned whole-match evidence decision in PARITY.md. Preserve the existing component, outcome and owner rules. Both owners record readback of the final documentation head on #5 before merge; no parity row is promoted.

- Complete MODE-15's raw observed Hill 112 path check on 10 canonical Assault starts, comparing all 30 full waypoints with the unchanged Source fixture; the three selected tests pass at 0b60e793.

- Finish the comparison-only R1 handoff: four checks at `db854ef7` report canonical 61/61 with no divergence while retaining raw 0/61. Fresh strict Clippy and formatting pass at `24433da4`; preserve the earlier lint failure, both eb15 review limits and exact input/frame provenance. No row promotion or Source rerun.

- Record the authorized R1 comparison result at `db854ef7`: canonical 61/61 checkpoints and all 600 stepped ticks match, while raw comparison remains 0/61 with the tick-0 Fuel presence difference. Preserve the first strict-Clippy unused-helper failure and make only the test-build delegate visibility public before retrying lint.

- Format the frozen comparison-only R1 currency rule and its regression vectors before the authorized four-check native run. No comparison rule, input or engine behavior changes.

- Add the explicitly authorized R1 comparison-only currency rule: absent Fuel/Munitions keys or exact absence markers use positive-zero defaults on both projected snapshots. Preserve every present value, the raw 0/61 result and all source/native traces. Add focused positive and negative vectors; canonical 61-checkpoint results and fresh review are pending.

- Merge the frozen aligned R1 test seam onto exact post-256 main d412aad6, preserving both complete histories and every incoming row, registry and fixture. Keep the measured 0/61 MISMATCH and tick-0 Fuel absence versus zero; earlier execution stays on its producing heads, with successor review pending and no reruns or row moves.

- Rebase the four existing MOV43/62/79/83 checks from accepted local `4873cd90` onto exact post-255 main `9e618217`. Preserve every incoming row, module, fixture and old predicate body; relocate the two owned DESIGN notes verbatim beside movement. MOV72 remains held. Prior passes retain their original producing heads; new focused validation is pending.

- Complete the aligned-replay handoff: final Source check at `23ad8570` reproduces the frozen trace and input receipt, with native evidence kept on `87dfae5c`. Retain 0/61 MISMATCH and the Fuel presence difference, document private artifacts and commands, and release S1 for Root.

- Extend the aligned Source recorder's unseeded-random refusal to module initialization. At `87dfae5c`, three focused harness checks, both registration guards, formatting and fresh strict core/simtest Clippy pass; aligned R1 remains MISMATCH at 0/61.

- Record the first aligned R1 native diagnostic at `cae6e358`: both engines complete 600 ticks and all 1,321 consumed random values agree, but 0/61 checkpoints match. The first difference is tick 0, player 0 fuel: Source absence versus native zero. Preserve full traces and correct a test-only visibility warning before strict Clippy. No runtime or row status changes.

- Format the aligned-replay test seam after the authentic Source freeze; no input, projection, command or runtime behavior changed.

- Freeze the first authentic aligned-input Source capture before Cargo: 600 ticks, 61 checkpoints, 1,321 consumed values and 15,063 unused, reproduced by a fresh capture at `864d6485`. Native alignment is pending.

- Add a test-only R1 constructor layout input and finite consumed-random tape at the actual Rust and pinned JavaScript consumers. Reuse #220's original projection, ten orders and 61 checkpoints without moving rows. Source capture, native alignment and comparison are pending at this implementation checkpoint; historical #220 remains 0/61.
- Normally merge exact main `9e618217` into the qualified ENG-04/13/14/48/66 candidate, preserving all incoming NET, CMB, BASE and Tutorial proofs and both documentation histories. Keep the five owned status cells and authentic replay bodies unchanged. The six-pass/fmt/Clippy evidence remains attributed to `df9a0cff`; this new integration has no execution evidence and awaits its six-check qualification and separate final review.

- Port the complete selected checks for ENG-04/13/14/48/66 after all six original checks pass together at `df9a0cff` (6 passed, 0 failed, 350 filtered), with formatting and fresh strict locked workspace/all-target Clippy passing. Preserve all incoming acceptance checks, other rows, fixtures and code. Historical failures retain their original head attribution; exact-final-head review and publication remain with Root.

- Integrate the five ENG-04/13/14/48/66 material and mine checks from reviewed `6a6d2a01` with fixed main `396f6d8a`, preserving the complete incoming test, fixture, registry and row content. Retain the original failed map-count run and its corrected single-test pass on their producing heads. Fresh six-check and strict Clippy qualification remains pending at this integration checkpoint; no row is promoted yet.

- Rebase NET2 snapshot and cadence checks onto current main, retain the six ported NET rows and held gaps, and move the two original NET2 design notes beside snapshot delivery history without changing their text.

- Mark CMB-61 ported privately after independent whole-row ACCEPT of `cfc8263e`. Change only its Rust evidence and Status cells; preserve all 160 acceptance cells and every other row/cell. Keep new passes at `25c76d6c`, Source capture at `7a762f65`/`a5411f79` and old main 396f component proof separate. No new execution, runtime change or publication.

- Verify the CMB-61 metadata comparator and existing firing consumers at `25c76d6c`: launch accuracy, x1.5 target preference and the simtest registration guard each pass, with formatting and strict locked workspace/all-target Clippy. Keep the authentic fixture and both earlier failures intact; CMB-61 awaits Root whole-row review and no status is changed.

- Compare CMB-61 input metadata recursively with exact f64 bits for JSON numbers, exact object key sets, ordered arrays and strict nonnumeric values. Replace the field-specific representation exception without mutating metadata or changing any replay comparison, input or fixture. Preserve both earlier failed test logs.

- Retain the renewed CMB-61 failure at `d01d213a`: exact `hitAt` comparison succeeds, then strict metadata equality rejects a choice actor's integer versus float `cooldown`. The accuracy test reports 0 passed and 1 failed; stop without widening normalization. Target-choice, registry and Clippy remain unrun.

- Compare CMB-61 metadata actor `hitAt` values by exact f64 bits before canonicalizing only those verified cells for strict whole-JSON equality. Keep every other metadata type, key and value strict. Preserve authored inputs, Source, authentic fixtures and all replay assertions; retain the earlier failure.

- Retain the first CMB-61 native test failure at `556a2ad5`: exact authored-input metadata equality rejects Source integer `hitAt` against the input JSON float before firing replay. Stop after 0 passed and 1 failed; target-choice, registry and Clippy checks remain unrun. Source generation/check and the formatting recheck passed. No predicate, input, fixture, runtime or row-status repair is applied.

- Apply the two whitespace-only changes requested by the CMB-61 formatting check. Preserve all test tokens, assertions, literals and the authentic Source fixture. The initial formatting failure is retained; native tests remain pending.

- Record the 16 CMB-61 flame firing scenes from pinned original Source, with 202 checkpoints. Generation and the serial byte check pass with x64 Node 24.21.0 under S3 caps. Preserve the old firing fixture and all row statuses; native comparison remains pending.

- Prepare two CMB-61 flame comparisons through the existing Match firing provider: paired trench/open/garrison launch accuracy and the x1.5 target preference with negative controls. Keep the ordinary 131 firing traces and 668 checkpoints unchanged. Add only an unapplied Rust/Status proposal for CMB-69. Authentic recording and native execution remain pending; no row status or runtime changes.
- Apply rustfmt layout to the two new MOV companion consumers after retaining the first format-check failure. Preserve assertion/literal order and all behavior, inputs and authentic fixtures; native compilation remains pending.

- Record authentic MOV terrain and World companion fixtures from `0e2334be`: four remaining Source generation/check commands passed with exact compressed-byte equality, covering twelve terrain scenes and two World branches (581 World ticks). Reuse the original five-callback capture/check from `3a97ed37`; native verification and row eligibility remain pending. Preserve the earlier failed mud-arena packet.

- Correct the private MOV companion's authored mud arena in both Source and native inputs: extend mud and matching depth through row69 while keeping the producer yard dry and half-churn's grass band at20 rows. Preserve the first shallow-mud aggregate failure and the successful original five-callback capture/check. All distance assertions, public commands and canonical actors remain unchanged; corrected results and native proof are pending.

- Reject streamed MOV captures missing successful path or snapshot results: require an own array result for findPath and an own object result for snapshotFor. Keep genuine undefined omissions limited to step/commands, preserve present values and leave thrown evidence unchanged. Source-only repair, with no executed mutation or test result.

- Reject incomplete streamed MOV evidence before companion generation: require constructor/action inputs, complete witness and error shapes, and matching case-local game/call identities. Preserve null step inputs and genuine undefined returns. This source-only repair changes no capture output or Source behavior and has no executed mutation or test result.

- Prepare bounded-memory original MOV evidence capture with synchronous gzip JSONL records and streaming companion readers. Retain every before/after field, constructor input/state and original callback, assertion and RNG operation. Preserve both parent 9e424 heap failures; the source-only successor has no execution, fixture or parity-status claim.

- Resume the private MOV speed companion with real constructor-rifle build admission, retained HQ rifle purchases and two authentic World physical movement branches (581 planned ticks). Preserve all 41 original Source assertion sites and nine selected terrain distance inequalities, and add recorder generate/check modes with first-failure output. Five native functions are source-written and registered; fixtures and all execution remain pending. Keep MOV03's outcome agreement and MOV04's missing fuel cap held, with no parity, runtime, guard or published PR256 change.

- Preserve the private MOV05/06/07 canonical-companion consumer draft before the priority PR256 rebase. Add twelve authored scenes, three registered native test sources and a separate original-callback recorder. Nothing ran and no fixture was generated. Static inspection found that the draft incorrectly expects a constructor engineer in Conquest, whose original startForce is rifle/rifle/MG. The setup remains unfinished; no actor, producer, admission or parity status was changed to bypass it.

- Rebase the combat vision checks onto main `66592ae8`, retaining all incoming content and relocating the three owned vision notes beside the existing core vision section. Preserve all seven focused checks, three Source oracles and historical failures. CMB-124, CMB-125, CMB-131 and CMB-132 remain ported; CMB-128 remains held for its complete border-ray regression. Earlier test results stay attributed to their original heads.

- Rebase the selected BASE checks onto main `cd5760c4`, preserving the Tutorial provider and its three ported rows. BASE-28 alone is a ported candidate, supported by complete B05, the paid-placement/collapse/rubble corridor and 61 exact Source component frame pairs at `0d2df9f8`; BASE-26/29/30/48 retain their provider gaps. Keep the owned DESIGN notes beside the wallet section and historical results on their producing heads, including nine selected passes, fmt and strict Clippy at `3c07bb9f`. The final rebased head requires fresh nine-check validation and independent whole-row review before publication.
- Normally merge landed World #202 main `9f0190ef` into reconnect `935dccdc`, retaining both complete tracking histories and the exact corrected socket test. All main runtime, tests, helpers, fixtures, CI, ABI/header and reference entries remain exact except the original test registration. Preserve the old interrupted evidence and keep prior test counts on their original heads. Under the owner's test-only policy, run only the named focused test; separate review, fresh hosted checks and the ordered per-worker head report remain required before publication.


- Update the reconnect acceptance test onto main `113ca151`, preserving its complete Legacy startup helpers, assertions and guards. Correct only the new test's expected map to the unchanged committed Default JSON after independent source review found that the shared constructor now expects El-Alamein. Keep every lifecycle and owned-Move check. The earlier 429-test proof stays at `8a849544`; fresh corrected-head native, release/C and platform gates remain required. Preserve the interrupted run and original map finding.

- Add one real-socket acceptance test for an owned Move after actual disconnect and same-seat reconnect. Check pause/resume ordering, stable match identity, fresh recipient decoding and the canonical runner outcome. The focused ci-test passes on Vostro (1 passed, 0 failed); the initial test-only token-type compile error is retained. Existing helpers, tests, runtime, wire and ABI are unchanged. Full workspace and independent review remain pending.

- Skip the per-move World memory copy when movement reads no remembered terrain and requests no route. Each World ground move cloned and refreshed the team memory and rebuilt its route knowledge (a full 91,700-cell rebuild, about 70 ms, for a team with no memory yet), then discarded it unless movement read it; the local defender did this about 211 times per tick. The move now runs first on a copy of the unit; if it read nothing, it is kept, and otherwise the unchanged prepared path runs. A temporary differential check required bit-identical results on 12,717 moves. Vostro, `ci-test`: `world_tick::original_world_steps_use_the_actual_runner_and_explicit_whole_admission` 972 s before the change, 51.7 s in the first focused run on pre-base-update head `e59059e60b8b9427b227aeb22d08a23e559f42c9`, and 53.9 s in the workspace run on acknowledged final head `624357c23c8f7183b0738014d60d23bd314270b0`. Found, left for later: when the fast path is skipped, the full rebuild still repeats for every such move.

- Prepare the two-client socket proof on merged World main `9f0190ef`, preserving the corrected test byte for byte, current main's complete startup helper and the three A registration lines. Retain additive tracking histories and all incoming source, fixtures, header and reference pin. The full zero-exclusion incoming patches remain disclosed as unequal. Earlier 445-pass local proof stays attributed to `0aa32a5f`; this test-only update runs its named focus, with fresh exact-head hosted checks and owner review still required. Hold publication until reconnect PR #209 lands, then qualify that next base separately.

- Update the two-client socket test onto main `113ca151`, retaining main's complete Legacy startup coverage and both documentation histories. Main's shared expected-map helper now uses El Alamein; the new test still creates Default. Restore this new test's exact complete Default expectation from the unchanged committed asset, as independently reviewed, without changing any assertion, existing helper, old test, runtime or fixture. The original timestamp failure and corrected old-head single pass remain attributed to `7dad7297`; this assembled head has no native proof yet and needs its own focused/full validation and separate review.

- Add one real TCP WebSocket test in which both ordinary seated clients issue owned Move and Stop commands in the same Rust match. Check decoded poses and movement outcomes against canonical goals, paths and exact outcome timestamps, plus recipient-owned feedback, held-set integrity and independent resync. Preserve existing tests, helpers, guards, wire and ABI. The first focused run compiled and failed only the new strict timestamp assertion (0 passed, 1 failed): pinned Source `e4e579a` stamps commands before the later tick increment. Correct that new assertion to allow the preceding clock and add stricter snapshot/native clock checks. The corrected named `ci-test` passes on Vostro (1 passed, 0 failed) under a 6 GiB/no-swap scope with four build jobs and one test thread; formatting and whitespace checks pass. Independent review, full workspace and exact-head hosted gates remain pending.

- Merge World main `9f0190ef` into the ownership socket test branch. Preserve the frozen test, main's complete startup body and all incoming runtime and fixtures. Retain both additive documentation histories and disclose the unequal complete raw incoming patches. The earlier 445-test proof stays on `fa8f602f`; focused socket proof, separate review, fresh hosted checks and the owner head report remain required for the successor.

- Normally merge Legacy main `113ca151` into ownership-test `86d17510`. Preserve main's complete startup lifecycle plus the exact three-line ownership registration, the frozen test and both documentation histories. Retain the full unequal raw incoming patches: startup differs only in full-index blob IDs; CHANGELOG and DESIGN retain their additions and this integration note. Exclude and normalize no Rust path. Initial native proof belongs to `86d17510` (429 passes, 105 completed sections, zero failed or ignored). Ordinary full validation, exact-head review, hosted checks and owner review remain pending on the new head.

- Add one table-driven real-socket acceptance test for foreign Move, attack-move, Stop and Stance in both seat directions with forged issuer fields, plus mixed selections. Assert exact existing denials, unchanged foreign command-sensitive state and the owned subset of mixed selections. The focused ci-test passes on Vostro (1 passed, 0 failed). Retain the first test-reader failure and compare the supported NaN pace field by exact IEEE bits. Existing helpers, tests, runtime, wire and ABI are unchanged. Full workspace and independent review remain pending.

- Normally merge Legacy main `113ca151` into World `1fc5fae9` after independent review of the four Rust/test conflicts. Retain every World source, test, harness and fixture byte, including the existing future-birth guards and three Buy regressions; the other three divergent source files merge to their exact World blobs. Preserve both tracking histories and attribute the parity notes to their historical checkpoints, without upgrading rows. The literal incoming-delta patches remain unequal because Legacy paths already exist in World; this update cannot use the documentation-only proof-reuse exception. Record the existing post-command refusal ordering for fresh Hermes review: World checks construction before production/scenario, while Legacy checks production/scenario first. Full new-head workspace/release validation, fresh hosted gates and Hermes acknowledgment remain pending. No native job or publication runs here.

- Qualify the post-LOG-17 World update under Julio's explicit authorization to add only `docs/parity/server.md` to the three tracking-document exclusions. Preserve the failed three-document proof and both documentation histories. With the same full-index flags, the four-document patches match exactly: 4,015,538 bytes, SHA256 `ba14018cbb227301ebefd40dead5c99003f96cff4cd15ed81878546069f2227a`. All 76 protected Rust/harness feature entries remain byte-identical; the four incoming source/harness files equal main. Reuse the original full local proof at `e6696418`, with zero new builds, tests or replays. Fresh hosted checks and Hermes' final-head acknowledgment remain required before World merges.

- Normally merge LOG-17 #208 main `0f267137` into World `80e50c1b`, retaining both complete tracking histories. Only one CHANGELOG and one DESIGN hunk conflict; PARITY merges automatically. Qualification is `NOTQUALIFIED`: the required full-index patch and object delta differ from main on `docs/parity/server.md`, whose automatic merge retains World/Legacy notes beside NET-17. No source correction or rule waiver is made. Earlier local proof stays at `e6696418` and hosted proof at `80e50c1b`; neither is a new-head pass. This source-only task runs no native jobs and cannot claim the local full/release skip. Root must resolve the validation blocker before publication, then obtain three fresh hosted checks and Hermes' final-head acknowledgment. Legacy clearance and all pending client/policy choices remain open.

- Rebase reviewed World `fc1e5039` onto separately merged CI #207 at `b44025a8` through the bounded World range. Retain the explicit LOG-29 integration boundary and every historical record. All other tracked entries remain exact World source except the workflow inherited from #207; diagnostic `2344cd6e` stays preserved and excluded. Run no native jobs or public actions. Independent source review, exact-head native/release/platform proof, Legacy host clearance and World comparison disclosure remain pending.

- Give the shared Rust CI job 60 minutes instead of 40, preserving every existing check. World run `38550473982` explicitly hit the 40-minute deadline on Windows and macOS; the cancelled jobs remain incomplete evidence. No runtime, fixture, assertion, dependency, runner or Vostro memory-limit change.

- Normally merge landed LOG-29 main `3ca105ed` into World `e6696418`, retaining both tracking histories and all protected source bytes. World’s 469 tests/110 result sections belong to `e6696418`; LOG-29’s 427/105 belong to `fe40b3ad`, not this mixed head. Only capped standalone formatting, whitespace, new-prose and preservation checks run here. Root owns mixed-head native/release/platform checks and the required World comparison handoff; Legacy host/envelope clearance remains pending.

- Replace two obsolete assertions after deliberate World admission, without changing runtime rules. Keep the Conquest/World mismatch witness, add a genuine unsupported Classic pair, and retain clock, queued-command and timer preservation while checking no events or retirements publish. After World elimination, compare the collapsed garrison's negative HP with the unchanged Source fixture and require firing to skip it without changing state, captured flight/XP, paid metadata, output or the end state. Both unchanged failures reproduce at `3e0d22f7`; 18 distinct focused tests, changed-file formatting and strict relevant Clippy pass on Vostro under 6 GiB/no-swap, four-job/four-thread caps. Original logs and protected inputs remain intact. Independent review and final-head full workspace, release FFI/C replay and platform gates remain pending.

- Carry the independently reviewed firing correction `8572f9e9` onto the main-based World source, retaining the restored Ground documentation and resolving only additive notes. The unchanged original World test target passes both tests on predecessor `af0145dd`, including its 58/2/2 actual-runner assertion, under a 6 GiB/no-swap cap. Those focused results remain predecessor evidence; the combined frozen head still needs its full workspace, release FFI/C replay and platform gates.

- Restore three Ground-main assembly, ingress-import and focused-validation records omitted by the complete World source projection. Preserve their original text and head-specific attribution. World `6ba5f42e` records 361 passes and one firing-admission failure, not a full workspace pass; release and final platform gates remain pending.

- Normally merge Legacy `efbd55c7` with main `0f267137`, retaining both additive CHANGELOG/DESIGN histories and incoming PARITY records. All 31 Legacy Rust/harness feature entries remain exact; four inherited Rust/harness paths equal main. Preserve the failed three-document proof at the `docs/parity/server.md` full-index line. Julio explicitly approved excluding only that fourth document because existing Legacy notes change its object IDs while the incoming NET-17 hunk is identical. The approved exact byte proof passes: 4,015,538 bytes, SHA256 `ba14018cbb227301ebefd40dead5c99003f96cff4cd15ed81878546069f2227a`. No native test, recorder or replay runs here; prior 443-test proof remains attributed to `84fb0efa`. Independent review and fresh exact-head hosted gates remain required before publication and merge.

- Normally merge frozen main `b44025a8`, including separately merged CI #207, into Legacy `84fb0efa`. Resolve one additive CHANGELOG hunk and one DESIGN hunk, preserving both complete histories and every source file except the inherited workflow's 40-to-60-minute deadline. Record the completed 443-test Vostro proof only for `84fb0efa`; retain its failed scratch-parser checkpoint as neither a native test failure nor OOM. No native job or publication runs here. Fresh candidate native/release/platform checks, Root publication and substantive Legacy 038/040/057 host/envelope review remain pending.

- Normally assemble exact Legacy `98d81b68` with main `3ca105ed`, retaining both additive CHANGELOG/DESIGN histories and all Ground records. Preserve Legacy runtime, harness, tests and fixtures except the three unchanged LOG-29 files inherited from main; its single convoy test is the only inventory addition. Recorded Legacy 442 tests/108 result sections and LOG-29 427/105 remain parent-only proof, not mixed-head execution. No native job runs here. Full workspace, strict lint/format, release FFI/C replay, exact-head platform checks and substantive Legacy consumer clearance under 038/040 remain pending; watcher receipt 057 is not clearance. No remote mutation or pending interface/policy decision is included.

- Verify the repaired Legacy/Ground source at `0bf55a16` on Vostro: 54 distinct existing focused tests pass, zero fail or are ignored. The original actual-tick repro, ordered failures, construction/research/Scenario, falling/recipient and real socket/ingress boundaries pass, with formatting and strict workspace/all-target Clippy. All native jobs use a 6 GiB/no-swap scope, 12 build jobs and 12 test threads, with zero OOM events. Preserve both failed workspace logs and the bounded pre-fix failure; an empty test-filter attempt is not counted. This documentation-only successor changes no runtime/test/fixture bytes. Independent new-hunk review and final-SHA full workspace, release FFI/C replay and platform gates remain pending; no publication or readiness action is taken.

- Normally merge Ground main `05947061` into repaired Legacy `d973120a`. Preserve both documentation histories and combine all preclock production, Scenario, construction and ground-order checks. Retain early Research, captured Construction before separation, and chronological legacy Scenario after Support and before Weather; neither connected phase remains listed as unavailable. Original Ground and Legacy fixtures/assertions, the sole Match/queue/event owners and current Human/host/input/table/terrain source remain intact. No World source is imported; focused combined-head validation follows, with final workspace, release and platform gates still pending.

- Repair actual-tick scene metadata after the clean `1a20b09f` workspace run failed on missing production buildings. Retain scenes now remove production rows and rallies only for discarded actor IDs; the shared aircraft/event scene also removes discarded rallies and canonically initializes replacement buildings. Kept producers, player research/technology, wallets, paid-job IDs, original assertions/fixtures and RNG inputs remain unchanged. The bounded unchanged repro fails with the same tick-zero admission error under a 6 GiB cap; post-correction and combined-head gates remain pending.

- Repair the shared room-runtime test arena's stale startup production metadata. Remove only discarded actors' production rows and rallies, and register replacement buildings through the canonical production initializer with empty rallies. Preserve constructor research, wallets, terrain, sections, effects, RNG and all existing host-event assertions. The retained full run at `ef7cec5e` exited 101 with 38 server passes and these two admission failures; the repaired source passes both existing focused tests, formatting and strict workspace/all-target Clippy on Vostro under a 6 GiB cap, with zero OOM events. Independent helper review, full workspace, release FFI/C replay and fresh final-head platform gates remain pending; no full acceptance or publication is claimed.

- Correct the snapshot recorder's selected field list after the isolated Legacy head reproduces both original snapshot/support comparisons failing on one extra `falling` field. Regenerate the bounded fixture from unchanged pinned Source, adding its actual empty falling arrays to all 219 selected outputs across 73 cases. Preserve every original field, complete output, active-list trace and exact assertion. Runtime, larger research/Scenario fixtures, reference and ABI 2/header are unchanged; focused native checks and final review/workspace/platform gates remain pending at this correction checkpoint.

- Normally merge Legacy `84eaa6ea` onto main `514e15f4` in an isolated source-only candidate. Retain both additive documentation histories, the repaired research recorder/setup, early research, chronological Say/Destroy, canonical falling/lifetime repairs and the real El Alamein socket lifecycle. Preserve main's Human receipts/path history, host/input, tables and terrain without importing Ground or World successors. Correct stale research, falling and Scenario parity descriptions without marking rows accepted. The 12 leaf passes and earlier combined host review remain parent evidence; all assembled-head native, independent review and platform gates are pending. No build, test, replay, recorder or publication runs in this phase.
- Normally merge NET-17 #206 main `5c1ff104` into LOG-17 `5a44b68b`. Retain both documentation histories verbatim; only CHANGELOG and DESIGN conflict, while PARITY merges automatically. The exact non-tracking patch equals main's own `b44025a8..5c1ff104` delta; all LOG-17 and LOG-29 source, recorder, fixture and assertion bytes remain unchanged. Reuse the full local `5a44b68b` proof (428 passes, zero failed or ignored, 105 sections, formatting, strict Clippy, release FFI/C replay), not a new-head local pass. Redundant local gates are skipped under the source-only base-update rule; three fresh exact-head hosted checks and Root's quiet settlement remain required. Keep #206 then #208 then #202 order, the 60-minute workflow and pending consumer/policy decisions unchanged. No builds, tests, recorders, replays or publication run here.

- Merge separately landed CI PR #207 (`b44025a8`) into reviewed LOG-17 `1db31d2d` in an isolated source-only candidate. Retain both additive tracking histories and main's exact workflow; all other tracked paths stay byte-identical to `1db31d2d`, including the four-second recovery witness and all older cases/assertions. Historical focused checks do not prove this merge. Fresh final-head native, release FFI/C replay and three-platform gates remain pending; no builds, tests, recorders or publication run here.

- Fix LOG-17's P2 recovery-stop witness: its eight-second nearest-store refill made the farther-store check vacuous. Use four seconds in the existing case and regenerate from original public `stepConvoys`: 15/30 rounds, 60 provisions, 120 ordinary fuel and zero emergency fuel, with useful farther inventory untouched. Assert recovered-but-not-full reserves and useful farther payer stock while retaining the exact comparator and nearest-first checks. Preserve every other fixture case/group, older test and runtime byte, including LOG-29. All six convoy tests pass in locked debug, `ci-test` and focused release on Vostro; exact test, Source generation/check, formatting and strict core all-target Clippy pass under sequential 6 GiB/no-swap scopes and four build/test threads. Correct the earlier nearest-recovery proof wording. Independent review, Root integration and platform gates remain pending; no runtime or API change and no publication.

- Complete LOG-17's missing local-service witness without runtime changes: one maintained recorder group and one table-driven convoy test compare nine original-JavaScript scenes at 11 complete-reserve and ordered-inventory checkpoints. Cover eight-second source refill, finite-stock continuation, nearest-first debit, store/radius/handoff filters, riders and dead/reserve-less recipients. Preserve all prior proof, including LOG-29's six cases and 30 checkpoints. All six convoy tests pass in locked debug, `ci-test` and focused release on Vostro; the exact new test, recorder generation/check, formatting and strict core all-target Clippy pass under sequential 6 GiB/no-swap caps and four build/test threads. Mark only LOG-17 `ported`, not `accepted` or whole-match/client proof. No runtime defect was found; the existing duplicate convoy paragraphs in DESIGN remain a documentation follow-up.

- Normally merge standalone CI #207 main `b44025a8` into NET-17 `96c41d99`. Preserve both additive histories, every NET-17 harness and LOG-29 recorder/test/fixture byte, and the exact merged 60-minute workflow. Earlier 96 proof is historical; fresh final-head focused listing, full workspace, format/Clippy, release FFI/C replay and three-platform gates remain pending with Root. No native jobs or publication run here.

- Give the shared Rust CI job 60 minutes instead of 40, preserving every existing check. World run `38550473982` explicitly hit the 40-minute deadline on Windows and macOS; the cancelled jobs remain incomplete evidence. No runtime, fixture, assertion, dependency, runner or Vostro memory-limit change.

- Normally merge LOG-29 main `3ca105ed` into NET-17 `d8b243b4`, preserving both histories, the exact listing harness and the convoy recorder, fixture and test. Earlier 426-test NET-17 and 427-test LOG-29 results remain parent evidence only; fresh mixed-head workspace, release FFI/C replay and platform proof remain pending.

- Add one focused creation-only listing check to the existing live lobby harness. Both Node and Rust preserve a listed room's initial title/visibility and keep an unlisted room absent after contrary later hellos. On Vostro, all four live cases, the original 38 checkpoints, 33 map metadata checks, existing failure paths, seven lobby tests, locked debug build, syntax, formatting and strict server/all-target Clippy pass under 6 GiB/no-swap and four-CPU limits. Mark only ordinary-lobby NET-17 ported, not accepted. Runtime and all baseline harness bytes are unchanged; full workspace, release FFI/C replay and final-head platform gates remain pending.

- Complete the missing LOG-29 acceptance witness without changing runtime code: the maintained convoy recorder adds six isolated finite-store cases and 30 ordered-inventory checkpoints from original JavaScript `stepConvoys`. One focused test proves 40-second rate-1 fill, half-rate scaling, zero-rate/inactive/source exclusions, partial occupancy and overshoot caps. Preserve all earlier fixture values and assertions. All five convoy tests pass in debug, locked `ci-test` and release on Vostro; recorder check, formatting and strict core all-target Clippy pass under 6 GiB/no-swap caps with four build/test threads and no cap-hit or OOM events. Mark only LOG-29 `ported`, not `accepted`; caller-provided rates do not prove supply providers, World or whole matches. No runtime defect was found; existing duplicate convoy paragraphs in DESIGN remain a documentation follow-up.

- Verify focused Ground `d41cbf2` on Vostro: all 30 existing construction, contact, orders, reactions, abilities, traffic, ingress and replay tests pass under locked optimized `ci-test` with 6 GiB memory caps and six build/test threads. Preserve every runtime, test, fixture and recorder byte. PR #202's World traffic and new rally-test failures remain on its separate source; the unchanged Ground traffic and Classic ability assertions pass. Independent integration review and final-head full workspace, release FFI/C replay and platform gates remain pending.

- Carry the exact ingress correction from `71f460ba` onto the focused Ground/main assembly, retaining its original repair notes below. Resolve one CHANGELOG and one DESIGN conflict without importing their unrelated `5185e171` context. The 17 distinct passes belong only to `71f460ba`; this candidate runs no native jobs and still needs Root's capped validation.

- Assemble the focused Ground stream by normally merging frozen `b6cbf406` onto main `514e15f4`. Retain construction, Attack/Retreat, moved-vehicle contact and their existing-observer/routing/Fog prerequisites, all original fixtures and current-main Human, host, input, table and terrain providers. Only one CHANGELOG and four DESIGN hunks conflict; both histories are preserved. No builds, recorders or publication run here. Ground's earlier 381-test result is parent evidence only; candidate validation and the retained ingress correction remain pending. The separate World ability guard changes Classic refusal precedence and needs a capped reproduction before correction; this assembly leaves its assertion and ordinary guard unchanged.

- Restore firing-provider refusal before actor lookup for unsupported or mismatched modes. Preserve the original error and unchanged regression, admit existing Default/Conquest and canonical World contexts, and retain World runtime/geography validation. The unchanged `6ba5f42e` regression reproduces the full run's Classic actor-mode error; the correction passes 18 distinct existing firing/ability/actor/recovery/admission tests and a separate final-source regression on Vostro under 6 GiB/no-swap, two-job/two-thread caps. Changed-file formatting and strict core/all-target Clippy pass. Original failures and protected inputs remain intact; independent review and complete final-head workspace/World/FFI/platform/client-stream gates remain pending.

- Move the complete World dependency source onto merged Ground main `05947061`, preserving the prior `005f44ef` tree before carrying the independently reviewed actual-tick adapter correction `d973120a`. Keep the original World oracle, Buy regressions, Legacy runtime and protected inputs. This is a source checkpoint, not a full-workspace pass; final-head native, release FFI/C replay and hosted checks follow.

- Use the equivalent byte-string form in the World traffic regression to satisfy strict Clippy. All five original failing core regressions and seven production tests passed at `358b663c`; the verification command then failed only on this style warning. No test values, assertions or runtime behavior change.

- Repair two World-added regressions exposed by PR #202 without changing runtime rules. Initialize the authored rally producer's canonical empty queue before its real rifle Buy, retaining all four Source stage comparisons. Replace the obsolete traffic no-movement expectation with exact known-open physical-baseline movement and complete unit projections, checking retained IDs and unseen passable cover. Import only Legacy correction `ef7cec5e`, preserving its exact recorder/fixture bytes and both additive documentation histories. The five original CI failures remain recorded; this successor has source-only checks, with capped native checks and independent correction review pending. Preserve the ability correction, all Buy guards and the unresolved 22.647 GB Node memory observation.

- Repair actual-tick scene metadata after the clean `1a20b09f` workspace run failed on missing production buildings. Retain scenes now remove production rows and rallies only for discarded actor IDs; the shared aircraft/event scene also removes discarded rallies and canonically initializes replacement buildings. Kept producers, player research/technology, wallets, paid-job IDs, original assertions/fixtures and RNG inputs remain unchanged. The bounded unchanged repro fails with the same tick-zero admission error under a 6 GiB cap; post-correction and combined-head gates remain pending.

- Repair the shared room-runtime test arena's stale startup production metadata. Remove only discarded actors' production rows and rallies, and register replacement buildings through the canonical production initializer with empty rallies. Preserve constructor research, wallets, terrain, sections, effects, RNG and all existing host-event assertions. The retained full run at `ef7cec5e` exited 101 with 38 server passes and these two admission failures; the repaired source passes both existing focused tests, formatting and strict workspace/all-target Clippy on Vostro under a 6 GiB cap, with zero OOM events. Independent helper review, full workspace, release FFI/C replay and fresh final-head platform gates remain pending; no full acceptance or publication is claimed.

- Correct the snapshot recorder's selected field list after the isolated Legacy head reproduces both original snapshot/support comparisons failing on one extra `falling` field. Regenerate the bounded fixture from unchanged pinned Source, adding its actual empty falling arrays to all 219 selected outputs across 73 cases. Preserve every original field, complete output, active-list trace and exact assertion. Runtime, larger research/Scenario fixtures, reference and ABI 2/header are unchanged; focused native checks and final review/workspace/platform gates remain pending at this correction checkpoint.

- Found and left for later: the ordinary-production Node fixture `--check` reached an observed 22.647 GB RSS on Vostro before parent termination; its exact allocation cause and lifetime peak remain unverified, and this is not evidence of Cargo-suite OOM.

- Restore ability provider-mode admission before canonical actor lookup: refuse Classic with a Conquest-scoped error while retaining Default/Conquest/World actor validation. Keep the existing refusal test, fixture and all Buy guards unchanged. PR #202 Ubuntu records 125 core passes and five failures; the ability failure also reproduces on the unchanged pre-Buy-correction baseline. This source-only successor runs capped standalone formatting, whitespace and preservation checks; focused final-head native verification is pending. Ground/Legacy retain the other failures, and complete World/workspace, FFI/platform and client-stream gates remain pending.

- Consolidate prospective and restored unsupported World birth checks into one focused regression, retaining every assertion and the separate unknown-Buy regression. Release the first test scene before creating the second. This leaves exactly one regression per confirmed finding; runtime and original fixtures are unchanged, and capped verification of this test-only successor is pending.

- Reject unsupported World future births before payment or training progress, using canonical newborn controls and the existing salvo/autocast guards across Buy, queued-command preflight and restored paid jobs. Keep supported authored held-fire actors and ordinary Conquest behavior. Return Blocked for unknown World Buy names at direct command admission, without converting component catalog or malformed-state errors into denials. Add three neighboring regressions and strengthen the supported completion check. Bounded pre-code witnesses confirm both findings; 43 focused tests yield 42 passes and one pre-existing ability-fixture failure, reproduced separately on unchanged baseline core and left for Root. Workspace formatting and strict optimized workspace/all-target Clippy pass on the correction runtime. Preserve original fixtures, failures and environment inputs; complete World/workspace, FFI/C replay, platform and client-stream gates remain pending.

- Verify World Buy correction at exact `e876de92` on Vostro with Rust 1.99.0 and locked optimized `ci-test`: 40 distinct focused tests pass, zero fail or are ignored, with the new regression also passing separately (41 executions). Cover production, recorded commands, ordinary recruitment/refusal, World prelude, Legacy caller and real ingress/startup boundaries. Workspace formatting and strict workspace/all-target Clippy pass. Audit unchanged source, every executed inventory, nine preserved binaries and original World/header hashes. Retain the original full-World exit-101 failure; its unchanged oracle, complete workspace, FFI/C replay, platform and constructor-RNG gates remain pending. Receive World Buy handoff replies 031/032 locally without public action or client-stream acceptance.

- Route recorded World Buy to canonical queued training instead of ordinary instant Conquest recruitment. Stage existing production admission, paid job identity and wallet debit so selected-producer/rally checks and MP-spent validation finish before any publication. Preserve denial order, queue limits, deterministic maker selection and ordinary/public ingress guards. Add one neighboring regression for recorded key order, paid queue identity, completion-only births, one-time spending and atomic refusals. Original World fixtures and environmental inputs remain unchanged; focused native validation is pending.

- Normally merge exact World test-reader successor `2b8fe651` into combined source `b57f56de`, preserving both histories and current Root/Legacy providers. Keep the ordinary restored-queue witness's actual queued key, exact refusal, recovery and World capability assertions rather than importing the older empty-queue expectation. Retain all other successor corrections and original fixtures. World Buy remains blocked; focused native checks and combined acceptance are pending. Receipt of Axel 029/030 and Julio 053 is local only, with no contract adoption or public action.

- Execute focused optimized native World/contact validation: 23 distinct tests attempted, 22 passed, one failed and none ignored. All three World contact tests and the affected ordinary contact, World routing and prelude groups pass. Repair test-only macro expansion, private accessor use, NaN refusal comparison, strict lint and the stored section `direction` projection. Preserve every original fixture and failed attempt. Formatting and strict all-target Clippy pass. The unchanged original World runner now reaches the authored training scene but still refuses its Buy through the ordinary Conquest purchase guard after 56 completed native advances and two logistics constructor refusals. Root-owned World Buy/queue integration, constructor RNG correspondence and integrated workspace/FFI/platform proof remain pending.

- Correct stale parity notes after the Legacy/World source union: ordinary research is connected, and canonical falling rows and validated legacy Scenario state no longer have blanket refusals. Keep affected rows in progress and distinguish focused leaf proof from pending combined native validation. No runtime, interface or fixture change.

- Normally merge exact World source `491a21f2` into Legacy/Ground/Root union `bc94fd89`, retaining both histories and all current providers. Resolve four tick-runner hunks, one research-consumer hunk and six additive documentation hunks. Preserve per-mode admission order, ordinary-only legacy actuation, captured construction and World income/convoy/region order. Keep repaired Legacy research/falling inputs, add the existing ordinary Production capability assertion, and retain exact World contact/full-gzip bytes. Source whitespace, pinned standalone formatting and preservation checks run; combined native/full/FFI/platform, constructor-RNG and full World proof remain pending. No Cargo/native run, protected-input change or publication occurs.

- Normally merge exact Legacy `84eaa6ea` into repaired Ground/Root `71f460ba` as a local source checkpoint. Retain both histories, construction and research/Scenario admission, chronological Say/Destroy/failure output, current providers and the repaired research/falling proof inputs. Resolve two tick-runner and four additive documentation hunks without changing assertions. Legacy's 12 focused passes and Root's 17 focused passes remain parent-only evidence; no Cargo/native run or publication occurs. Combined focused/full/FFI/platform gates and concrete legacy host review remain pending. ABI 2/header, reference, profiles, dependencies and workflow are unchanged.

- Repair the retained ingress refusal test after Ground integration: its bare `build` flag failed canonical construction validation, and its blanket automatic-exit expectation no longer applied to construction workers. Assign a rifle squad to a damaged constructor-created HQ through `execute_assist`, verify supported core retreat, and retain the temporary ingress AutoRetreat refusal, garrison guard, malformed-row rejection and no-publication assertions. On Vostro, the exact test and all 17 distinct affected ingress/construction/reaction/order tests pass under locked optimized `ci-test`; combined workspace and final platform gates remain pending. Production ingress, ABI, reference and profiles are unchanged.

- Normally merge frozen Ground `b6cbf406` into current Root `5185e171` on a local source-only branch. Preserve both documentation histories and current Human, host, input, table and terrain providers. Independently verify Ground's 614 source hashes, 381/0/0 optimized tests in 97 result sections, formatting, strict Clippy, release FFI, C linking and 32 formation cases/215 spots with zero differences on Vostro. These results belong only to `b6cbf406`; combined focused/native/platform checks remain pending. No ABI, wire, reference, profile or public-admission change.

- Record Root's exact `c09eb985` Vostro proof: 410 optimized tests passed, zero failed or ignored, across 103 result sections; release FFI, strict C linking and 32 formation cases/215 spots with zero differences. Formatting and strict Clippy passed on unchanged source; Root independently checked 731 tracked-file hashes and all 410 names. Public run 38492494443 has 410/0/0 on Ubuntu, Windows and macOS. Earlier recovery-stopped runs and separate Ground/Legacy/World, constructor-RNG and full-game gaps retain their own status.

- Record the explicit PR #198 merge at `514e15f4`, whose tree equals verified `c09eb985`. GitHub marked #197 and #200 merged through provider ancestry, not separate merge commands. Keep the approved ABI 2 header, reference pin and runtime/harness source unchanged.

- Correct stale unpublished-consumer and missing-client-inventory wording for Axel's draft PR #201 at `9551d3976e9145c81030cf5a81ec7f0764b04d12`, explicitly not for merge or adoption. Distinguish owner-reported Linux build/automation on Rust `92fb7fe` from earlier live/package evidence on `03a49ac`; accept no client rows and retain fresh live, Windows/macOS, input/physical, decoder and rules-query gaps. Table transport #199 remains unagreed and unimplemented.

- Record Vostro project registration and the explicit approval to retry the consolidated PR publication and separate diagnostic backup. Preserve pending validation and the original failures.

- Save the Linux development handoff with exact pushed input/table/terrain, Ground, research/scenario and World checkpoints, known Windows/research failures, stopped-by-user validation and restart commands. Stop local Mac jobs for the transfer; preserve source and compact evidence before removing task caches and temporary copies. This checkpoint does not mark unfinished gameplay or platform checks complete.

- Normally combine trusted commander ingress, the LF-stable internal startup-table producer and verified terrain fixtures in one publication candidate. Preserve all main modules and each constituent runtime, test and recorder, with only additive export/documentation convergence. The expected inventory is 410 tests (401 inherited, three table, four ingress and two terrain checks); fresh combined native/platform proof is pending. Earlier component results remain tied to their producing heads, and the changed Windows takeover witness still needs execution. No table transport is imported or enabled.

- Reorder the socket takeover witness after PR #198's Windows run reported an aborted JSON read. Receive and assert the real notification before attempting that write, and demand no later reads from the retired socket. Keep the strict shared receiver, current decoder/control assertions and direct-Hub stale-connection admission test unchanged. The failed log is retained; fresh exact-head native and platform verification is required.

- Answer Axel's ingress review 044 in the design notes: attached seat indices remain stable across takeover, the 120-callback hold is terminal post-win handling, and mixed eligible unsupported actors cause a temporary whole-command service refusal. Record the exact garrison/work guard scope separately from the prototype's per-unit command behavior. Runtime, tests, wire and native evidence are unchanged; final-head platform checks remain required.

- Correct the detached Human observation document's stale native status after Axel's acknowledgment 042. All four component tests passed in the 401-test Linux, Windows and macOS run for merged PR #196. Broader Human behavior approval and actual host scheduler integration remain pending; runtime and fixtures are unchanged.

- Publish the bounded trusted-room commander input candidate after `17179f2` passes all 405 optimized workspace tests, strict Clippy, formatting and release FFI. All 401 inherited test names remain, alongside four ingress regressions. Normally join main `92fb7fe` with no Rust, harness, reference or CI file changes from the tested head, and correct the README trusted-host status. Final-head platform checks and Axel input review remain pending.

- Remove two redundant formatting borrows in the ingress refusal test after `40a778b` passed all four focused admission/lobby/socket tests and formatting, then strict Clippy stopped on those expressions. The same Debug comparison and every assertion remain intact; runtime and fixtures are unchanged. Remaining full native gates need the new head.

- Correct the commander socket test's reconnect lifecycle after `82e3540` passed two admission tests and one lobby test, then failed by reading a unit immediately after start. Start resets the decoder's unit rows and carries no units; the test now checks that empty baseline and waits for the first actual snapshot before checking the retained held-fire flag. Runtime, decoder and original fixtures are unchanged. The failed log is retained; fresh native verification is pending.

- Retained the root-reviewed startup test lint closure `3b84f7c` through normal ancestry in the commander-ingress candidate. Only the identical direct rows privacy assertion changes beyond its repaired startup parent; ingress production and all four new tests retain their source-reviewed bytes. Exact-head combined native proof remains pending.

- Normally retained the independently source-reviewed startup test successor `81cd1ef` in the isolated commander-ingress candidate. It preserves genuine Scenario refusal and supported Default lifecycle/privacy assertions, including optional mine-material field presence. Ingress and startup production bodies remain unchanged by this convergence; combined native verification is pending.

- Added the first commander input path for already trusted native rooms: Move, attack-move, Stop and Stance use the existing core parser and recorded queue. The host assigns the current stable seat and next simulation boundary, reserves sequence numbers above existing same-seat keys, and preserves preloaded/future inputs and reconnect ownership. Real tick denials retain the existing four-per-second feedback throttle. Unsupported actor exits and other command families remain guarded. Four focused admission/socket tests are written but unrun; original-source checks reproduce 93 command traces, 344 steps and two route-recovery branches. Native and host review remain pending.

- Preserve canonical startup-table documentation JSON with LF checkout attributes. PR #197 Windows failed the exact-byte comparison to accepted content while the Rust fixture comparison passed; isolated `core.autocrlf=true` checkout changed the accepted payload from 30,618 to 30,619 bytes by converting its final LF to CRLF. The scoped attribute restores the accepted bytes and hash without changing producer, fixture, schema or test source. Fresh platform proof remains pending.

- Normally combine the exact verified internal table producer `b682891` with trusted-startup main `92fb7fe` in a separate publication tree. Preserve all producer, recorded data, schema, fixture and original-source harness bytes, plus all canonical main modules. The producer constituent passes 368 optimized workspace tests and all gates; main carries the checked 401-test startup baseline. Final combined 404-test and three-platform proof remain pending, with transport and Unreal adoption separate.

- Flatten the startup-schema anyOf refusal condition to satisfy strict Clippy without changing short-circuit validation or output bytes. Exact predecessor `b9e9bb7` passes all 3 debug and 3 optimized startup-table tests, 7 economy tests and formatting; strict checks stop on this single style finding. Fresh successor gates remain pending.

- Add an internal Rust startup-table producer from the full canonical Catalog and 17 maintained source-export additions, with pinned schema validation and exact missing/null/number-tag preservation. Extend the existing Node recorder with the complete 64-table payload and 1,743 numeric IEEE754 leaf values; its bytes match accepted candidate hash `5de90a79...2efd` while the original 47 tables and economy fixture stay unchanged. Three written Rust correspondence/refusal tests and platform byte proof await a compile lease. No transport or ABI change.

- Prepare terrain fixture publication by normally joining verified evidence `89061b4` with current main `92fb7fe`. Preserve the exact tested producers, recorders, fixtures and exporter from `a81b4f2`, together with all current-main runtime and server bytes. Deliver the 4.3 MB native corpus as a separate release artifact instead of duplicating 61 MB in Git. The earlier 367-test Mac proof and archive producing identity stay on a81; fresh combined 403-test Linux, Windows and macOS checks are pending. No core, FFI, wire or Unreal adoption change is included.

- Verified the terrain fixtures on macOS arm64 at `a81b4f2`: two focused debug tests, two optimized tests and all 367 optimized workspace tests pass, along with strict Clippy, formatting and release FFI. Independent copied binaries pass all four focused runs. The release exporter produced 33 map files and 17 complete World scouting receipts; every numeric bit, row order and omitted key matches Source. Wrong-commit and existing-output refusals preserve evidence. Record all output hashes and the 4.3 MB native archive identity; publication and Unreal adoption remain separate.

- Add maintained original gameplay terrain fixtures requested for the Unreal ground port: all 33 authored maps, 661,799 cell centres and 33,000 deterministic query points. Record a real World scouting history with 398 actors, 32 actions, 17 receipts and 273,678 complete cell rows. Native query/collector consumers and an export tool are written but uncompiled. Bind export provenance to the actual build identity and clean status, refusing an older executable or foreign Source inputs. Keep integer levels, derived metres and interpolated metres distinct; no rendered mesh, whole World tick, ABI or wire change is claimed.

- Reproduce and fix the falling test helper's `E0597` at `falling_tests.rs:132`: retain both original contact strings before the blast loop, preserving cell order and the reused damage context. All 12 distinct focused Legacy tests pass on the Vostro, including both ordinary production checks, four caller checks, selected Say, both falling and both Destroy checks, and the real El Alamein socket lifecycle. Fix the redundant catalog borrow exposed by strict Clippy without changing assertions; the affected Say test, formatting and strict all-target Clippy rerun pass. Preserve failed logs, Source fixtures, footprints, section HP, queue-refusal atomicity, admission guards, reference pin, ABI 2/header and the optimized profile. Full workspace, release FFI, C-link, combined-tree/platform proof and Unreal review remain pending.

- Repair the ordinary research fixture's missing building footprints and out-of-bounds HQ. Use unchanged Source `placeBuilding` on an authored 96-by-96 flat scene, preserve starter stamps and sections, and build matching native metadata through canonical World mutations and registration. Retain 2,429 full steps, 4,810 phase observations, research pause/access/out/away/postwinner checks and two immediate births. Require the actual restored-training refusal reason, preserving clock, queued input, RNG, events and successful recovery after queue repair. Retained x64 Node 24.21.0 replay evidence matches the current recorder and fixture hashes; no Source regeneration or native compilation/tests ran in this source review. Later focused and full native gates remain pending, and earlier raw failures and parent-stopped attempts are preserved.
- Remove the unused legacy Destroy `cell` local without changing contact order or effects. Format the repaired setup and record the reviewed research-scene construction and exact later serial validation targets in DESIGN. Preserve admission guards, reference pin, ABI 2/header, profiles and single-owner Match/queue/events; no Unreal or table-transport adoption.

- Fixed the first coherent legacy caller compile failure: the reusable Destroy damage context borrowed a cell contact ID that was dropped at the end of that cell (`E0597`, `contact_id does not live long enough`). Contact IDs now live through the full blast loop and remain assigned in the original y/x cell order; the same damage context, callback sequence, emissions and failure prefix are unchanged. No Cargo rerun has been performed.

- Update the trusted startup socket regression for actual validated legacy Scenario admission. Run the complete lifecycle on authored El Alamein and require both real ClientViews to decode its tick-60 public Say and empty-objective HUD, preserving every Source metadata field and public-map privacy check. Replace the obsolete Scenario refusal with a genuinely misbound trusted Default-map attachment that preserves lobby/accounts/identity and emits no partial start or snapshot. Keep terrain, Fog, unit retirement/publication, resync, reconnect and replacement assertions. No production/core/FFI changes; coherent native verification remains pending.

- Compose the actual ordinary Research/legacy Scenario caller with the public Say and canonical falling readers. Narrow Scenario snapshot admission to the validated migrated legacy state, preserve chronological public rows and add the fifth-family consumer arms. Extend the existing contiguous five-map replay with all 21 selected boundaries, 42 seat results and 14 Say rows, including actual Bridge bodies at ticks 8400/8401 and the retained 516-section comparison. Original input-only and falling/motion fixtures remain intact; source review and coherent native validation are pending. No FFI, packet shape, spectator or privacy-policy change.

- Add internal selected-seat projection of the original public legacy Say shot row and empty legacy Scenario objective HUD. Validate the complete batch before recipient publication, retain older buffered message ticks and preserve ordinary visibility filtering for other effects. Legacy-only admission requires the canonical provider preflight and actual tick caller; AIR, falling actors, ambiguous throws, general scenarios and public transport adoption remain outside this slice. The selected Source comparison and malformed/future message rollback checks are written; native verification is pending.
- Read live falling sections from the canonical Environment owner for ordinary recipient snapshots. Keep current-position team visibility, source insertion order and unrounded debris geometry, omit settled bodies, and remove the quiet composition placeholder and unsettled-body refusal. Three pinned-source scenes pass 28 actions and 70 whole recipient-list comparisons, including 84 real Great Bridge bodies. The native consumers are written and formatted but uncompiled; no host, role or ABI is enabled.
- Connect ordinary research and the bounded legacy map scenario to the canonical tick caller. Validate research/production and scenario state before the clock and after boundary commands; reject foreign live point-owner slots while preserving neutral None; run research after optional vision, and emit typed Say plus actual Destroy terrain effects after support timers and before weather while undecided. Keep one event/failure prefix owner and ordinary queued Production unavailable. Add contiguous five-map caller, Great Bridge tick-8400 structural HP, winner-gate, preclock refusal and late-failure tests. Preserve Human event ordinals and exact original four-family output fixtures. Native validation and dependent Say/falling projection remain pending.

- Normally consume cleared legacy scenario runtime `b31f8f7` into the separate ordinary caller. Preserve its five-map complete Source replay, Great Bridge tick-8400 section transition and real post-commit failure prefix. Provider bodies are unchanged; ordered caller hookup and native validation remain pending.

- Normally join the cleared ordinary production and research provider `dd62df3` into verified startup publication `ccfa017` in a separate caller worktree. Preserve the real research and immediate recruitment source recorder and the ordinary nonempty training queue refusal. Actual caller hookup and combined native validation remain pending.

- Verify trusted ordinary startup at `3b84f7c`: all 401 optimized workspace tests, strict Clippy, formatting and release FFI pass. An independent audit retains all 399 prior test names and passes 14 copied affected server checks. Normally incorporate schema-documentation main `4867984` without changing runtime, test, harness, header or reference source; fresh platform and Axel host review remain required.

- Replace the startup privacy test's one-element rows loop with the same direct assertion. The real socket and ClientView lifecycle passes at `81cd1ef`, then strict Clippy stops on that loop; this successor retains every privacy and lifecycle assertion and needs the remaining native and platform checks.

- Correct the startup test's optional mine-material assertion after the exact `08b378d` native attempt compiled and failed before any test passed. Original `mapForClient` and both complete committed Default/El Alamein assets omit `layers.mineMaterials`; the helper now requires an empty array only when that optional field exists. Complete map equality still protects field presence, and private-mine/material/script exclusions remain unchanged. Production output and admission are untouched; the failed log is preserved and fresh native verification remains pending.

- Track the trusted host's interim refusal of all five legacy-trigger maps explicitly in MODE-79 and MAP-14, as Axel acknowledgment 036 requires. Preserve the original Source target of running their triggers in every mode; host Scenario actuation/admission and the separate authoring-format decision remain pending. Strengthen the startup refusal regression with actual before/after lobby equality, and capture only map width in its private-mine iterator. No runtime or admission rule changes; native verification remains pending.

- Correct the trusted startup lifecycle scene after the exact `7e26c58` native test refused El Alamein's canonical legacy Scenario before attachment. Use the supported authored Default map for the complete real socket/decoder lifecycle, and retain El Alamein as a genuine Scenario refusal with no start/snapshot, room, receipt account or match-ID publication. Keep its complete public-map mine/material/trigger exclusion checks separate. Runtime admission and every decoder lifecycle assertion remain intact; the failed log is preserved and successor native validation is pending.

- Prepare a pure trusted room, Human and startup candidate from `32670c2`, normally joined with current main `d1f2fb5`. Extract only the seven reviewed server startup files from `d9941e3` to `7784525`, retaining their exact bytes and the original startup design. The 399-test native result belongs to `32670c2`; new startup decoder/socket and full native validation remain pending. Ground and construction are kept in their separate candidate, and concrete host/envelope review remains required before merge.

- Prepare Source-compatible trusted ordinary startup over the existing Match and recipient receipt owner. Bind the immutable authored/public map, lobby settings and human commander roster before attachment; send resume, playing lobby and the 13-field start before snapshots. Full start cells and Fog establish the same seat baseline, later snapshots use XOR Fog, reconnect preserves the match ID, replacement gets a new safe integer ID, and current-socket resync requests the existing full unit/list delivery. Public network start and restart remain denied. Replace obsolete tests that expected a full Fog object in the first snapshot, retaining stale-write and enqueue-loss checks; add safe-ID rejection and a real decoder/socket lifecycle regression. Source review and native validation are pending at this checkpoint.

- Add canonical World commander/local-defender admission to moved ground contact through the existing actor/runtime guards and wear owner. Keep ordered mud rows and post-contact dust decisions; map mine owner -1 only to the World local defender, retaining positive commander alliances. Crushing, hostile mines, unsupported World profiles and ordinary negative actors still refuse. Fresh Vostro Source recording and maintained --check pass for 12 scenes, 24 observed/pristine steps and 48 contact boundaries, agreeing with the preserved diagnostics. Three focused native tests are written and formatted, not compiled or run; constructor RNG and full World replay remain open.
- Fix the World tick recorder's Linux portability refusal by comparing exact validated decompressed bytes instead of gzip headers. Preserve the frozen gzip, all original 8+1 traces, state/Number-bit/RNG checks and payload SHA256 b9801ae89b8cf71ef33a3b3271adbd89dd55c78a8fff9f7f0ac7053784ba6ea8 (89,592,087 bytes). Independent streaming comparison confirms only OS byte 9 differs; the actual check body rejects altered payload, truncation and corrupt CRC in small samples. Full 118-step Source regeneration and all Cargo/native/strict/release gates remain unrun at this source checkpoint.

- Checkpoint a source-only normal merge of frozen World caller `7f9c886` and Ground contact `b6cbf40` for the Linux handoff. Preserve both parent implementations and evidence. The imported contact call runs after movement and before firing, but its ordinary-mode guard still refuses moved World actors. No World contact admission change, combined native acceptance or new Source replay belongs to this checkpoint; development stopped at the user's handoff request.

- Normally retain the reviewed Ground diagnostic closure and exact missing-Firing test setup repair in the separate World caller. The same inherited setup still retained startup row 4; remove that row explicitly before the intended malformed-metadata dispatch, preserving all refusal assertions. Four source-reviewed lint forms keep short-circuit evaluation order. This avoids carrying known diagnostic and test failures into the first World workspace gate; combined native execution remains pending.

- Align the inherited ordinary research consumer with its approved phase scope. It now requires Research connected and Production still unavailable, since ordinary Buy is an immediate boundary operation and restored ordinary queues refuse. Keep all 2,429 complete Source steps, real boundary births, outputs and setup unchanged. World queued training retains its separate live-building receipt; native execution remains pending.

- Remove private queue-field access from the new cross-crate World admission test after exact source recheck. Compare the public next boundary, pending count, controls and path requests; preserve the separately recorded Technology setup and all wallet, lab, event and fault assertions. No queue API or runtime changes are added, and native compilation is still pending.

- Normally compose the source-reviewed rally drift presence correction with the World caller. Preserve actual movement retirement and require both drift presence and its rally subtype when a later reaction reads it. A new reaction route clears the retired subtype; the mixed-order reader follows the same presence rule. Original 129-step Source history is retained, with native verification pending.

- Correct the new World firing-admission test to compare the actual public queue snapshot, controls and path requests. Independent source review caught Debug formatting of MatchCommands, which has no Debug implementation, before native compilation. Runtime, Source fixture and assertions are unchanged; native execution remains pending.

- Retain the existing live-flight, grenade-ticket and weapon-metadata guards as shared read-only admission before World commands. Source review caught malformed firing timers and XP that otherwise failed after a queued payment; the new whole-boundary test preserves the real recorded input and wallet on refusal. Ground-only World admission also rejects restored queued naval/AIR/rail births before later publication. These source repairs and tests remain unrun.

- Wire real World ground tick orchestration through canonical actor, routing, recovery and final-object owners. Research runs after vision, completed buildings train at their live turn, and final captured income precedes real convoys and current-region capture. Read-only admission refuses unrepresented logistics, AIR, rail, carrier, construction, shared work, explicit tactical and support capabilities before commands or clock. A near-complete neutral-region fort transfer refuses before the tick. Ordinary research is now connected through the same checked helper while ordinary restored training queues still refuse. Native verification remains pending.

- Add a trusted fresh-scene finish hook that stages the existing canonical finish/sample before publication. Fresh queue, clock, runner, output and finish guards prevent replay rollback or input consumption. The real World finish witness covers declared Nations input and atomic refusals without resetting native random state; tests remain unrun.

- Preserve all eight original World traces and add one separately authored wind/wallet scene with real tier research and a paid HQ rifle queue. Pinned x64 Source check passes nine scenes, 118 steps and 1,538 phase entries, with pristine replay agreement and byte-identical old case bodies. The new complete-state consumer intends 58 actual native steps and two logistics constructor refusals. Original constructor wind correspondence remains unproven; source-fixed random input is not a native constructor RNG claim.


- Normally include the source-reviewed production admission and original research recorder in the separate World caller. Preserve ordinary restored-queue refusals and existing World publication ownership. Actual phase wiring and coherent native verification remain pending.

- Require active Unit drift before interpreting its rally subtype, and clear that subtype when an actual cover, spacing or back-off reaction installs a replacement route. Fix the mixed-input projection to respect drift presence. A pinned original-source history records a real Buy, 129 movement calls, rally completion and a cover route that remains intact when the squad can answer fire. The native differential test is authored; execution remains pending.

- Preserve the actual findPath endpoint when a spacing or cover reaction publishes its accepted route. The existing canonical control is admitted before routing; endpoint publication occurs with the final Unit/control commit, with no inferred outcome or second route store. A real World spacing reaction now checks cold-to-warm memory, the authored cover endpoint and unchanged random state, bringing the continuation to eight source-written tests. Native execution remains pending.

- Normally compose the source-reviewed World ground actor/lifecycle and routing providers into the separate sole-caller continuation. Preserve emitted prefixes, canonical local visibility, real recovery, lazy World terrain reads, full-memory retry versions and region march/home rules. Shared commands and reactions merge without source conflicts. Whole World admission remains closed until reached inactive-phase policies and complete caller review are finished; combined native verification remains pending.

- Extend the existing physical destination and reaction helpers to validated World actors without adding a player seat or choosing a remembered routing view. World spacing threat selection borrows the canonical local visibility vector; the implicit local lookup refuses instead of indexing a missing commander. Keep ordinary owner bounds and Player visibility checks unchanged. Add two real-World-constructor witnesses for idle local reactions and visible armed threats, bringing this continuation to seven source-written tests. Whole World admission and native verification remain pending.

- Connect canonical World sampling and commander/local visibility at the existing early tick beats in the still-guarded caller. Ordinary death records now borrow the canonical actor economy slot, omitting the local defender from commander losses, and World removals retain actual cached object facts through the existing World route owner. Ordinary sampling, visibility and route retention remain on their existing paths. Full World actor runtime, admission and native verification remain pending.

- Normally include the canonical borrowed World actor policy, including unsorted local visibility membership, in the separate caller continuation. Commander economy remains singular and local defenders gain no lobby or wallet row. Reached phase adapters and whole World admission remain under development, with no native claim.

- Preserve final captured World income facts through completed ordinary retirement and wire the accepted income, real convoy and current-region tail in the still-guarded caller branch. Reject incomplete callback prefixes, duplicate or conflicting identities and missing objects. Keep administrative removal records separate from ordinary death callbacks and move committed region effects once into chronological output. A fifth real-World-constructor test checks captured order and read-only fact refusals; native World tick admission and verification remain pending.

- Correct the new World command prelude test to inspect the canonical request state through the existing public MatchCommands accessor. Independent source review caught two cross-crate reads of its private field before compilation; runtime, fixture and comparisons are unchanged. Native execution remains pending.

- Add the actual World guard-home snap and voluntary retreat completion rule to the separate caller continuation. A displaced guard clears only its path and attack intent before command completion, without updating the grid. Voluntary World retreat uses the 15-metre home radius; forced and ordinary completion keep the endpoint/path/speed condition. Reuse the existing staged support timer body for inert World cooldowns, with read-only key, team, finite-output and active-effect guards. Four real-World-constructor tests are written and formatted but not run. Whole World tick admission remains closed while actor and routing providers are assembled.

- Normally retain the source-cleared World tick plan and unchanged eight-trace original recorder in a separate caller continuation from the final runtime bundle. Actual World actor adapters and caller admission are under development; no World tick or native acceptance is claimed.

- Join the reviewed World routing provider with the ground actor and captured recovery checkpoint. Preserve the stronger canonical team/economy checks and all existing source fixtures. Far medic movement now reaches the real World memory route owner; native compilation and whole-caller replay remain pending.

- Record ten original World ground-actor traces with 49 actions and 59 snapshots, preserving all 399 startup actors, 616 structures and 3,012 sections. Add an uncompiled native component consumer for neutral visibility, firing, damage, ordinary retirement, Munitions abilities and expired timers. The fixture explicitly restores a recorded component boundary and does not claim constructor or full-tick parity.

- Port captured World recovery through the existing frame and actor owners. World bases include finished production buildings; local troops retain zero-resource reinforcement behavior, local medics heal and route through the actual owner route entrypoint, and neutral mine discovery preserves bit 31. Six original-source traces with 30 actions and independent source review pass; native component checks remain pending.

- Adapt ground weapon targeting, team claims, projectile source checks and damage to canonical World actors. Permit matching World mode and its existing local defender while preserving complete Environment membership, ordered event sinks and ordinary mode guards. Ordinary retirement now resolves enemy bounty through canonical alliances and keeps actual removed unit facts without indexing a neutral wallet. World ability timers and visibility use the same actor policy; instant abilities and actual aimed launches charge the existing Munitions wallet at the Source boundary. The original component oracles and bounded runtime source review pass; final combined source review and native checks remain pending, and no World caller is enabled.

- Project the canonical World local owner as Source -1 in existing firing and Environment event JSON helpers. Internal owner identity, effect order, sinks and ABI 2 stay unchanged; the previous unsigned projection exposed the internal sentinel as 4,294,967,295. Native event projection checks remain pending.

- Permit a canonical World local actor in the shared read-only construction activity check used before generic commands. Keep paired build/control validation and every paid construction capability guard; this fixes the unrelated local-owner rejection before a commander ability without enabling World construction.
- Bind supplied World ground facts to their current canonical unit ID, owner and kind before route/home preparation, while permitting prepared existing-exit pose and health changes. Add same-ID foreign owner/kind refusal witnesses preserving actors, queue and memory. This source admission fix has not run native checks.

- Isolate physical World route scenes with fresh native matches, preserving history within each original scene. Add two actual original walkRoute witnesses for deferred no-read and terrain-read publication, including cached object pose after motion. Update only existing cached World bound-unit facts after movement to preserve source object-reference semantics, without adding visibility membership or changing terrain/Fog/delivery cursors. Source checks pass; native execution remains pending.

- Restore fresh derived path and request caches between independent World ground oracle scenes, matching their separate original Game instances while retaining incremental history within each scene. This test-only source correction has not run native checks.

- Validate World ground actor team binding through the shared game-only actor helper before path preparation, retaining one canonical actor policy and using the complete coordinated prerequisite. This source-only follow-up has not run native checks.

- Add source-backed World ground route, home, march and traffic adapters over the existing actor policy and scheduler. Retry failures use the full accepted team-memory version, unknown World cover uses its remembered open baseline, and neutral traffic reads the existing local actor visibility without a commander seat. Deferred movement observations publish memory, Fog, ledger and rebound path history only when traffic or a search actually reads terrain. Replace the earlier test that deliberately refused unknown World cover. Original x64 recordings cover 58 policy/contact cases, 24 route-history reads and five retry attempts; native checks and whole World caller integration are pending. Active AIR, rail, enabled logistics and unconnected tactical paths remain refused.

- Keep borrowed actor visibility membership independent of order. The canonical World local defender records maintained-grid order, so a binary search could miss visible targets. Add an unsorted-membership witness without sorting or changing the canonical vector; native execution is pending.

- Add a borrowed actor policy for ordinary and World ground providers. Preserve the existing local defender's owner -1, team, visibility and zero resources without adding a commander seat or mutable actor store. This internal source prerequisite does not enable the World tick and has not run native checks.

- Normally include final main `d1f2fb5` in the separate internal runtime bundle. Its tree is identical to the already incorporated ordered-event head `a068dd8`, so provider, ABI 2 and CI source bytes are unchanged. Combined native verification and interface review before publication remain pending.

- Normally join source-cleared Ground and construction successor `bf293cc` with the trusted room and Human bundle `32670c2` in a separate checkout. Keep the accepted six-command Cover regression, canonical queues, chronological event receipts, private recipient projections and immutable parent evidence. Source files merge without conflicts; combined native verification and publication remain pending.

- Normally combine the source-cleared trusted room and event projector union `e56a627` with Human commander union `6f213a5` in a separate source-only bundle. Preserve detached private observations, canonical command queues, chronological shot ordinals and three-owner observation receipts. Only additive documentation conflicted; combined native verification and publication remain pending.

- Prepare a separate source-only normal union of the trusted room host and recipient shot projector at `ee9e5dc` with the current-main ordered-event frontier at `a068dd8`. Preserve the canonical provider owners, ABI 2, optimized test profile, recorded consumer inputs and chronological receipts. Resolve duplicate command and support initialization seams, and retain both quiet engineering event assertions. Combined native verification and publication remain pending.

- Load recorded artillery crater levels into the recipient-effects consumer through canonical World mutations. The original map starts flat, but Source allocates mutable heights at tick 101, so the tick-102 boundary correctly carries cell 2023 at level -1. Remove the obsolete flatness assertion, preserve immutable initial terrain and fog history, and retain every original output/refusal assertion. The failed d7eb0c7 native attempt remains recorded; fresh validation is pending.

- Preserve one Match and its canonical fog query history per recipient-effects trace. Reload recorded public boundary inputs and use a disposable base-field query before complete-frame admission, including the live-flight refusal boundary. The fresh-per-boundary consumer lost the departed shooter's same-vision-tick fog circle, producing zero contact rows where Source produced one. Keep all original fixtures, comparisons and refusal witnesses; fresh native validation remains pending.

- Set the recipient-effects test crate's macro recursion limit to 256 for its complete existing unit snapshot. The compiler reached the default expansion limit; every field, assertion and original fixture is retained. Production runtime and stack limits are unchanged.

- Update the carrier and aircraft fixture serializers for typed MatchSample timelines. Their Default and Conquest scenes retain the same Conquest JSON, and incompatible Territories samples fail explicitly. Runtime, assertions and original fixtures are unchanged.

- Update the quiet engineering consumer to use the ordered tick report's Environment iterator. It still checks that no Environment effects were emitted, while event ownership stays in the single report sequence. The original source fixture and runtime are unchanged.

- Move read-only room attachment admission before the snapshot test module to satisfy strict Clippy item ordering. The method body and every test are unchanged; no lint allowance is added.

- Update the support refusal regression after canonical strike ownership moved into routing admission. Assert the direct support InvalidRecipient refusal and the earlier complete-snapshot Rules refusal separately; retain every delivery rollback assertion. The prior run passed 19 snapshot tests and failed this outdated expected error. Runtime behavior is unchanged.

- Correct the room lifecycle fixture to use Map weather when living weather is disabled, as Match admission requires. The first two real-event host tests pass; six Hub cases stopped at fixture construction before reaching their assertions. Runtime guards and test assertions are retained.

- Fix the first room-host compile errors by using fixed clear weather and explicit player story slots in the lifecycle tests. Use the pinned Rust toolchain's `try_update` atomic alias with the same ordering and overflow check. The failed compile ran no tests; native verification remains pending.

- Add two room-host regressions using actual rifle Flight and building-section Hurt events. They check retained failure output, refusal after a tick fault, Current capture without delivery, Scheduled delivery once and empty scheduled discard. Source review is clear; native verification is pending.

- Compose the trusted room host with chronological tick output and ordinary recipient shot projection. Preserve successful scheduled batches, current-frame catch-up isolation and typed late-failure event/retirement prefixes. Unsupported AIR, persistent flight/falling actors and ambiguous throws remain explicit frame refusals. The combined native proof is pending.

- Wire trusted room reconnect, abort-safe shutdown, canonical ending results and connection-scoped write accounting. Read-only attachment now validates every seat's ordinary lists before publication. Expected send and enqueue loss disconnects the affected seat instead of faulting the match. The old enqueue-fault regression is replaced with healthy-peer delivery, drop pause and full reconnect coverage. Original Source roster replay passes 3 traces and 11 operations; 7 Hub and 3 socket tests are written, with native verification pending.

- Save the unfinished trusted room/server integration before the requested pause. Preserve current source and unexecuted tests, record known attachment, reconnect, socket-failure and lifecycle gaps in `docs/checkpoints/2026-10-13-pause.md`, and make no compiled or full-server readiness claim.

- Add the source-written native room runtime over the existing Match, selected recipient collector, global raw list versions and host timing. Add read-only attachment admission, one caller effect batch, source pause/resume and 120-callback ending decisions. Transport integration and coherent native verification remain pending; public start and complete gameplay are not enabled.

- Normally merge the verified host timing, snapshot delta, list-version and socket-accounting providers into the engineering delivery branch. Preserve each provider's original fixtures and existing code; the new room integration and combined native proof are pending.

- Refreshed the consolidated server delta, list, backpressure and timing frontier in PR #137 onto ABI 2 main `13a8d1f`. Preserved both changelog histories and all server source, original-source recorders and fixtures. Only additive changelog entries conflicted; fresh combined-head platform checks remain pending.

- Added host tick catch-up with the source's four-tick cap and backlog drop, plus snapshot cadence from rolling timing percentiles. Snapshot phases are recorded only on scheduled snapshot ticks; sustained spare capacity recovers the interval. Timing inputs and counter capacity are checked before mutation. The original-source recorder covers 8 meter traces with 747 samples and 7 clock traces with 34 polls. The combined server checkpoint passes 23 debug tests, 173 release workspace tests, strict Clippy, formatting and release FFI at 315f46a. Actual room-loop wiring remains pending; AI keeps its recorded schedule.

- Integrated the server delta, list and socket backpressure checkpoints with the reviewed core ancestry. All original server tests and source fixtures are retained; final native checks remain pending.

- Added socket-local snapshot backpressure with the source's 256 × 1024 UTF-16-unit limit, one owed catch-up frame and stale-socket callback isolation. Write tickets reject duplicate completion and capacity errors before changing counters. Watcher sockets above 4 MiB receive the original 1013 close decision. The original-source recorder matches 13 traces, 54 callback steps and 12 watcher cases through both mode branches. Native checks and room transport wiring remain pending.

- Added ordinary-room shared wreck/node list versions and World recipient-local list history, composed with the unit delta ledger. Full resync and reconnect reset include lists; invalid frames retain delivery state. List equality compares JSON content without depending on object key order or integer/float spelling, and checked version updates cannot partially overflow. The original-source recorder matches 7 traces and 75 steps, including removal of stale delta flags. Native checks and room snapshot wiring remain pending.

- Added recipient-local unit delta ledgers for changed rows, ordered removals, held fingerprints, full resync and start/reconnect resets. The original source oracle matches 68 traces and 409 frames, including actual recipient snapshots from all 33 authored maps. The ledger accepts already filtered rows and rejects malformed or duplicate rows before changing state. Independent source review is clear; native checks, snapshot production and room simulation remain pending.

- Embedded all 33 original authored maps (1,349,980 JSON bytes) in a separate private server catalogue and added native match construction without Node, filesystem map reads or a reference checkout. Cached validated maps remain immutable; each match gets independent mutable world state. Original mines, materials and triggers are retained. Public map routes still use their filtered assets and refuse editor credential access to private data. Room simulation and generated World startup remain unfinished.

- Added an ordinary recipient-effects consumer for the preserved full-step Source fixture. It asserts 157 snapshot boundaries, 785 seat projections and 90 shot rows, including chronological batches, hidden identity removal, local fog clipping and exact numeric bits. It uses fresh Match-bound receipts and leaves native RNG untouched. AIR, live-flight and unsupported-payload refusal witnesses are included; four falling frames remain Source-only, and companion/skipFog scenes are excluded. Formatting passes; native execution awaits the coherent host cycle.

- Resumed ordinary RTS recipient event projection over the canonical ordered tick batch, preserving firing, support and direct environment order before selected recipient publication. Aviation, live projectiles, falling bodies, operative small-arms and throws without retained provenance still refuse explicitly. The isolated dependency union preserves Destroy and carrier commands with one Match initializer, and reads public support rows from canonical Game strikes instead of the retired parallel support list. Source review and native verification of this union remain pending; FPS behavior and public interfaces are unchanged.

- Add a borrowed ordinary ground shot projector that stages the whole selected batch before recipient publication, preserves Source regular/local visibility and identity rules, and computes launch-event fog bounds with canonical geometry. Reuse the existing JSON zero normalizer for every producer type; source review caught and fixed its earlier Environment/Support bypass and a missing Point import. Add whole-batch metadata refusal protection. Independent original checks pass ten traces, 337 full ticks and 835 recipient results; the ordered runner consumer and native verification remain pending.

- Record original ground effect delivery in 10 traces: 337 complete Source ticks, 835 seat results, 36 emitted events and 37 seeded draws. Check event order, hidden identity filtering, fog limits on launch extrapolation and scheduled batch reset with no selected recipients. Preserve live-flight, falling and aircraft snapshots as refusal witnesses; native replay remains pending.

- Correct the scuttling atomicity regression to use the recorded startup scene with two live owned units. The first engineering native check passed the orphan-membership guard, then found that the original selected scene contained only one owned unit before the actuator ran. Runtime and Source fixtures are unchanged; fresh combined gates remain pending.
- Normally joined the frozen human observer/state/quiet-policy proof with the current main and chronological-event candidate in a separate branch. Preserved approved ABI 2 and canonical command dispatch, adapted human routing to the current Environment receipt guard, and exposed ordered tick-event hurt projection. Historical human native results stay on their ABI 1 prerequisite branch; all nine unchanged original-source fixture checks pass, while this new union has no compile or native acceptance.

- Verified the composed human observer, attention state and bounded quiet-policy callback at compiled `f011ce1`: 17 focused debug tests, all 280 locked workspace release tests, strict all-target Clippy, formatting and release FFI pass. Independent copied binaries pass 17 tests in each profile; final artifacts and complete failure history are saved outside the build cache. Host scheduling, all-seat delivery, canonical command admission and full AI remain pending.

- Registered the shared human fixture decoder once per library test crate, fixing the strict duplicate-module lint. State and policy assertions reuse that decoder; external integration tests remain separate crates. Runtime behavior and source fixtures are unchanged, with final native gates pending.

- Used a stable descending group-count key for idle human camera scans, preserving equal-group order and fixing the strict Clippy gate. All 17 focused debug and 280 workspace release tests passed before this lint repair; final exact-head gates remain pending.

- Corrected the human observer refusal snapshot helper to read existing canonical rows directly in deliberately unsupported contexts. The first focused human library run passed nine tests and exposed this helper's guarded-getter unwrap; runtime mode admission and actual fixtures remain unchanged. Complete native checks are still pending.

- Fixed the first human proof compiler errors: retain a reference to the delivered victim before consuming the filtered unit vector, and name the packet type in two no-view assertions. No policy, ordering, timing or RNG behavior changes; the original failed compile log is preserved and native checks remain pending.

- Normally consumed the independently reviewed human observer cache-identity correction in the bounded policy assembly. Original packet APIs and private state leaves remain intact; this complete source union still needs independent reanchor and its first native cycle.

- Added a bounded native strategic callback on the ordinary human attention schedule. It rebuilds policy from detached camera-filtered facts, preserves minimal Move/Cover/Buy/Tech shapes, and stages private human and policy state together. Three real Source openings provide complete packets at seven actual deliveries and three raw planning calls outside scripted think beats. The new policy replay and RNG/refusal assertions are written but unrun; observation cache repair, canonical admission and full human AI remain pending.

- Normally combined the resumed human state proof with the detached observation and checked bounded commander prerequisites in a separate policy assembly. Both parent histories and their distinct evidence remain intact; the observer cache-identity review finding and new native composition checks remain pending.

- Resumed the human commander proof: registered cap, locality, urgent resumption and atomic-refusal tests, and captured raw original planner attempts before input filtering. Reset now retains subscriber alert identities and accepts a trusted current seed for fresh timing. A real two-grenade Source replay protects reset identity and first-active seed timing; native compilation, policy composition and command acceptance remain pending.

- Checkpointed paused human commander development, preserving source-only timing/input/state components, original denial and cap/locality/resumption receipts, and unfinished shared proof tests. The cfg seam tests are not registered or compiled; the pre-pause allocator reset patch lacks its identity witness and review. All human native checks, complete policy/producer/runner integration and unavailable ground Attack/Retreat actuators remain pending. No tests or development continued after the pause.

- Added the detached ordinary human commander state provider: camera attention, real owner alerts with shared identity, urgent interruption and resumption, fresh-view planning, input timing/caps/locality, and delayed raw attempts. Three opening traces and two real grenade-alert traces record 441 full Source steps, 12 delivered views and 12 physical inputs. Native component tests replay the actual facts and Source-collected policy output, but have not run. The native policy callback, observation producer, ground Attack/Retreat admission and Match scheduling remain pending; delayed attempts do not claim actuator acceptance.
- Preserve canonical path-cache history when a human observation publishes prepared routing arrays. Rebind the selected recipient's storage only after packet and receipt validation, keeping other recipients' caches intact. The original-reader check adds two route-history scenes and 24 route queries; four native observer tests are written but remain unrun pending the coherent state and planner proof.

- Pause the human observer at source checkpoint `e529409`. The original-reader check records four scenes, 48 views and three hurt batches; no native test or coherent build has run. The owner cleared the `404a948` producer repairs and navigation cleared its borrowed accessor; the final filtered-packet successor still needs independent review and native acceptance. Single-seat publication is implemented, while all-seat delivery coordination remains separate.

- Rebuild the human commander's strategic packet from validated camera-filtered detached rows, with original screen memory in the observation oracle. Keep current packet facts and research intact, and refuse forged rows without reading Game.

- Add a complete existing strategic packet producer for the ordinary human commander, with decoded own move goals, delivered visibility and ordered 60-second sightings. Stage recipient memory before publication and filter real owner hurt frames without losing reset/append ordinals. Four original-reader scenes record 48 views and three hurt batches; native checks are pending.

- Bring source-reviewed human commander timing, raw input helpers and detached common view types into the isolated observation producer branch. Native acceptance remains pending.

- Prepare a separate human commander observation branch by normally combining checked commander `be1cb2c` with ordinary Default `262926e`. Retain both Cover and Entrench dispatch and canonical owners; this new union has no native acceptance yet.
- Added an isolated legacy-trigger runtime provider for source-ordered public Say and canonical Destroy damage. Destroy uses the shared World/Combat damage owner and emits committed effects as they occur; LastHit stays in canonical combat history. An x64 pinned-source recorder now captures all five shipped trigger maps, 21 selected complete-step frames and a failure injected after Great Bridge damage commits. Native compilation and the sole tick/recipient integration are pending.
- Record both owners' acceptance of the startup-table v1 content/schema candidate and its strict revision/refusal policy. Delivery remains unagreed, and the six ABI 2 calls, runtime producer and Unreal adoption are unchanged. No content, schema or inventory bytes changed.

- Add an unagreed startup-table content/schema proposal for consumer review: all 47 compiled tables plus 17 source-derived public constants, a portable generator, exact field inventory and independent table/formation hashes. Table transport, additional FFI calls and Unreal adoption remain pending explicit agreement.

- Replace inherited private queue access in the ordinary production-refusal test with public command count/boundary observations and a real enqueued Unsupported order. After the rejected tick, clear the restored production queue through its canonical reconcile API and verify the same recorded key receives its Unsupported denial on the next successful tick. Keep the original Source failure fixture and all preclock state, RNG, fault and event assertions. No runtime or guard changes; native verification remains pending.

- Correct the ordinary research replay's capability assertion to require Production to remain unavailable while Research is connected. Keep every complete Source projection, phase/order check, immediate-birth comparison and ordinary nonempty-queue refusal. This matches the bounded caller integration; queued World/Classic training and broader production actuation remain separate. No runtime or original fixture changes, and no native validation is claimed for this consumer successor.

- Recorded four complete original ordinary tick traces with 2,429 steps, 4,810 research observations, seven commands and two immediate recruitment births. Added an actual-runner consumer and two original restored-queue failure witnesses. Observed and unobserved Source replay agree; native execution awaits the sole tick owner's research hookup. Retained unsupported restored queues rather than inventing a Conquest mode object.

- Added read-only admission for canonical research and live-building production phases, including actual World context, foreign queue rows and prospective numeric overflow. Ordinary Conquest keeps immediate purchases and refuses nonempty restored training queues. World queued AIR and logistics publication remain unsupported. Training publication also checks the canonical Aviation and reserve owners before using an ID. Full tick hookup and native proof are pending.
- Added a separate paired caller oracle for the same five legacy-trigger maps. It applies the declared seed 123 and wind before the first original `sim.step`, records actual per-seat `snapshotFor.falling` rows across 21 complete-step checkpoints, and retains the prior projection traces and failure prefix exactly. The Great Bridge checkpoint preserves all 516 structural rows and confirms 84 failed bridge sections at zero HP. The pinned x64 regeneration and original-field retention checks pass; native comparison remains pending.

- Added recorder assertions for the exact Great Bridge structure list at tick 8400: 84 bridge sections begin intact at 2,400 HP and finish failed at 0 HP. The pinned x64 source fixture remains byte-identical after regeneration.

- Extended the pinned x64 complete-step oracle with an observed legacy phase timeline. It records actual Say, Destroy callback and emitted-shot order, support cooldowns at scenario entry, and wind state before and after living weather; the Great Bridge witness confirms cooldown advancement precedes scenario actions and weather advances afterward.

- Added an isolated legacy-trigger runtime provider for source-ordered public Say and canonical Destroy damage. Destroy uses the shared World/Combat damage owner and emits committed effects as they occur; LastHit stays in canonical combat history. Say validation now rejects noncanonical or unsafe execution IDs, and match preflight bounds captured point owners to the actual commander slots. The x64 pinned-source recorder captures independent falling-body inputs and Great Bridge structural section HP/state before and after tick 8400. Native compilation and the sole tick/recipient integration are pending.

- Put the ground-contact module declaration in rustfmt order. The frozen `b45ed53` native run passed all six focused contact, construction and ground-order tests, then formatting exited 1 on this declaration alone. Module bodies, fixtures and test behavior are unchanged; final gates for this successor remain pending.

- Create the five extra HQs in the two ground-retreat scenes through real Source building placement and matching native World registration/publication. Their earlier generic births omitted footprints and failed whole-tick retirement admission. Use valid nonoverlapping sites while preserving finished-own-HQ selection and the physical garrison-exit choice change. Source regeneration covers 28 cases, 48 commands, 30 steps and 110 snapshots; all other 26 cases and all recorded orders are unchanged. Production guards and nearest-HQ behavior are unchanged; native execution of this successor remains pending.

- Compare complete ground-contact JSON rows by IEEE numeric value while retaining array order, field presence and nonnumeric types. The frozen contact run passed the refusal test and stopped on Source integer zero versus native floating zero in the mud row. Signed zero and tagged bit strings remain distinct. Runtime, recorder and fixture values are unchanged; this test-only successor has not run natively.

- Connect actual moved-vehicle ground wear to the canonical World owner. Preserve Float32 wear, wet and below-sea multipliers, look-only journal updates, both mud-transition rows, and dust after terrain contact. The frozen construction warm-route failure showed the missing real contact at cell 792. An unchanged Source full-step recorder covers six scenes and 12 steps; two native component tests and the existing full construction replay await execution. Crushing and hostile mine detonation remain explicit unsupported boundaries, with the broader GroundEffects phase still unavailable.

- Detach authored construction prime values before injecting them into Source. Later repair ticks had mutated the saved input reserves, so native replay began with depleted provisions before the repair command. Regeneration changes only two recorded action inputs back to the authored 0.001 and 0.002; all 2,013 expected snapshots across 29 cases remain identical. Construction and logistics rules are unchanged. The frozen native failure is retained; this successor has not run natively.

- Retain the construction test caller's effect batch across ticks, commands and authored priming, matching the unchanged Source capture lifetime. Append only actual ordered TickReport events and reset only for a new case. All 29 cases are append-only: seven emissions across three boundaries produce 24 retained row occurrences. Producers, failure payloads, Source recorder and fixtures are unchanged; the frozen empty-batch failure is preserved and this successor has not run natively.

- Corrected construction effect readback for private Source undefined sentinels: omit only null Hurt owner/local fields and null owner on section-collapse rows when comparing public event JSON. The complete 29-case audit covers 24 retained row occurrences; required fields, explicit false, numeric zero, event order and all other assertions stay exact. Source recorder, fixtures, wire producers and partial-failure ownership are unchanged. The frozen native failure remains recorded; this successor has not run natively.

- Compare only the two optional Source stance switches by their effective boolean value in the full construction replay. Source unset Hold Fire and Hold Position produce the same off flags as native false; the reader rejects missing fields and values outside boolean/null. Recorder, fixture, other exact assertions and gameplay are unchanged. The frozen native failure remains recorded; this successor has not run natively.

- Rebuilt command-control rows for the replacement actors in the original combat/death scene, using the same constructor as canonical startup. The combined workspace stopped with three combat tests passing and one missing-control refusal; the construction retirement guard and expected Source outputs remain unchanged. This test setup repair has not run natively.

- Established the missing-Firing-row setup in the GroundAttack admission regression by explicitly removing actor 4's retained startup row before dispatch. The pure Ground/construction `ac2919c` workspace attempt passed 95 core tests and failed this first assertion; its six-order queued Cover test passed. Runtime guards, original fixtures and subsequent control/capacity refusal assertions are unchanged. Fresh native verification remains pending.

- Prepare a pure Ground and construction candidate from source-cleared `bf293cc`, normally joined with final main `d1f2fb5`. Apply only the four reviewed Core lint edits from `64dd57d`: preserve short-circuit order in the Attack, Retreat and forced-row let-chains, and use the existing control map membership query. Retain the earlier combined `d9941e3` strict failure, which reported four diagnostics before any tests ran. Exact-head native and three-platform checks remain pending.

- Fixed queued Cover after accepted waiting Attack, Assist and shared-project Join orders in the combined construction/GroundAttack caller. Cover now inherits the stored waiting anchor with the existing finite-coordinate check, rather than failing the boundary or querying a changed target. A real recorded-batch regression is written; native execution remains pending.

- Normally joined the source-reviewed construction and GroundAttack continuation with the final ordered-event frontier and consolidated original providers. Retained canonical paid-work cancellation, command observers, original source fixtures, approved ABI 2 and the optimized test profile. Resolved shared command, World transaction and typed timeline conflicts without adding mode capabilities, and removed a duplicate route endpoint assignment introduced by automatic merge. This new combined source requires owner review and its own native proof; earlier parent results remain separate.

- Addressed the first combined construction/GroundAttack compiler failures before any tests ran: restored the paired ability-test control binding, retained routing query lifetimes, and committed the new observation receipt only into the temporary construction draft before search. Applied the exact checked PR #193 canonical support snapshot/factory migration to Game.strikes and SupportTiming, retaining original fixture bytes and explicit raw/AIR refusals. The failed strict log contains 11 compiler errors; formatting had passed, and fresh compilation plus all native tests remain pending.

- Independently verified the internal World plan and maintained recorder at `4f8d9f9`: all 8 traces and 116 original steps pass pristine replay, the seven earlier case projections remain identical, and 203,578 patches reconstruct the captured state losslessly. The phase/actor/supply/retirement gaps are source-reviewed; no native World runner or interface change is claimed.

- Prepared an internal World tick integration plan from the actual pinned controller and accepted split/epilogue providers. Recorded concrete actor, path-version, unknown-terrain, timer/payment, production, supply, rail and retirement seams before any caller interface change. Reused the maintained World source recorder instead of adding a second suite: 8 traces, 116 original steps and 1,512 phase entries pass original/pristine comparison and lossless delta reconstruction, including post-finish income/capture and neutral guard behavior. Its seven earlier case projections remain unchanged. This evidence is source-only and native World dispatch remains pending. Frozen original-constructor and ordinary candidates are unchanged.

- Normally retained verified main `8f27227` in the separate construction/GroundAttack candidate, including the accepted recipient-known terrain traffic adapter. Existing dispatch, path callbacks, ordered output and source fixtures remain intact. Corrected the sole caller receipt to report connected TrafficKnowledge once instead of listing it as unavailable; the existing actual-runner regression protects that truthful receipt. Combined native verification remains pending and no frozen proof branch changed.

- Prepared the source-reviewed construction/ground caller for a coherent native cycle by normally retaining the ordered-event publication parent, current main and the central 40-minute CI budget. Core and simulation consumer bytes remain exactly `c501e12`; the approved ABI 2 header and server provider bytes come from those accepted parents. New combined native and platform results remain pending, and earlier ABI 1 branch FFI evidence is not an ABI 2 consumer result.

- Adapted the three remaining construction, aircraft and carrier replay timeline readers to the shared MatchSample enum after independent source review found their obsolete struct-field accesses in the normal union. Each preserves the original Conquest `{t, vp}` projection and explicitly refuses Territories. Runtime, inputs, original fixtures and every state comparison are unchanged; this combined head still awaits native compilation.

- Migrated the inherited quiet engineering snapshot consumer to require an empty owned TickEvent result, preserving its original source fixture and state comparisons. Ground full-step checks now require exactly one typed GroundAttack receipt instead of matching a planned Debug name. These integration consumers have not run on this combined source head.

- Normally joined the source-reviewed ground Attack/Retreat provider with the separate construction and ordered-event caller. Both parents retain their single command queue, path scheduler, paired work cancellation, immutable placement drafts and prepared observation receipts. GroundAttack now validates before input and after publication, executes after attack-move before reactions, and reports one typed receipt. The original ground capture covers 28 cases, 48 commands, 30 full steps and 110 snapshots; combined construction/ground native compilation and tests remain pending. Automatic garrison retreat, logistics and unrepresented modes remain refused.

- Corrected two stale construction assembly statements found by independent source review: the real phase hooks and consumer event migration are attached. The source recorder independently reproduces 29 cases, 113 actions, 1,919 steps and 2,013 snapshots; combined native verification remains pending.

- Normally incorporated the reviewed ordered-event test-helper lint repair into the separate construction assembly. The predecessor passes 105 debug and 270 release tests with final lint/format/FFI checks, while this construction caller still awaits its own combined proof. Runtime and source fixtures are unchanged by this annotation merge.

- Migrated the construction replay to the caller's chronological event result. Its declared quiet scenes compare direct environment effects in order and reject unexpected producer families instead of filtering them away. Original source fixture and all existing state comparisons are unchanged; the combined construction runner has not compiled or run natively.

- Connected canonical construction to the single ordinary tick: paired admission before input and after publication, worker capture after autocast, and ordered completion/repair before late unit capture. The actual construction receipt is now reported once; accepted builder retreat uses the provider's paired cleanup instead of the old blanket refusal. The 29-case source fixture and construction consumer remain unchanged pending owned event migration and combined native proof.

- Normally joined the source-reviewed construction provider and ordered-event caller in a separate assembly. Both canonical producer sinks and paired builder cleanup remain intact; construction scheduling, consumer event migration and combined native proof are pending. Frozen ordered-event and AIR candidates are unchanged.
- Retained the newly published AIR frontier by normal merge so the event closure has one accepted parent instead of a misleading crisscross comparison. Runtime, event source fixtures and the approved ABI 2 header are unchanged; exact combined platform checks remain pending.

- Verified ordered tick outputs on the Mac (arm64): 105 focused debug tests and all 270 release workspace tests pass at `625705e`; final strict Clippy, formatting and release FFI pass at the annotation-only `ad90eac`. Independent hashed copies pass 105 tests in each profile. Three original complete traces reproduce 375 steps and 103 chronological shots, including real launch/route-failure and section/later-origin failure witnesses. The publication closure normally retains current main, approved ABI 2 and the central 40-minute CI budget; its fresh combined platform and host checks remain separate from the earlier ABI 1 branch library proof.

- Normally incorporated the current main server-helper frontier into the ordered-event closure. Core event code and fixtures remain unchanged; complete combined platform verification is pending, and component evidence does not establish an attached room loop.

- Normally joined the published AIR parent and approved ABI 2 ancestry into a separate ordered-event closure. Core event bodies and original fixtures remain the verified event predecessor; the combined publication head awaits fresh platform checks. The earlier event static-library result remains ABI 1 branch evidence, not ABI 2 consumer proof.


- Marked the shared aircraft component snapshot wrapper as intentionally unused by the detached-event runner test, fixing its strict-lint failure after all 105 focused debug tests and 270 release workspace tests passed at `625705e`. The annotation changes no helper body, runtime, input or fixture. Final lint, formatting and release FFI checks remain pending; the original failure is preserved.

- Resumed the ordered tick output checkpoint with direct producer emission sinks, per-command dispatch observers and one caller-owned failure payload. Committed section, blast, burn and retirement effects remain available when a later operation fails; removal facts and completed wreck/bounty/lifecycle prefixes are reported separately. The new unchanged-source replay covers 3 complete traces, 375 steps and 103 chronological shots across firing, ground support, aircraft AA and late fire damage. Native compilation, failure regressions and host integration are pending; frozen AIR evidence and original fixtures are preserved.

- Checkpointed unverified ordered tick output work at the user's pause. A transient TickEvent sequence and TickFailure payload are written, with AIR, ground-support and operative consumer migrations; no compile, native test or complete mixed-event Source replay has run for this branch. The late-failure ownership regression, per-command observer hooks, host bridge and complete emission-order audit are unfinished. Existing AIR proof and original fixtures remain preserved; this checkpoint is not integration-ready.

- Added the aircraft and anti-air registries to construction newborn-ID admission after independent merge review found that an orphan AIR row could survive a paid static birth. Extended the existing placement rollback test to preserve all represented state for either orphan registry. Native execution remains pending.

- Prepared a separate construction proof branch by normally joining the checked AIR caller. Build/Assist and Board/Unload/aircraft command variants remain on the single queue and path scheduler; the original construction fixture is unchanged. Construction phase wiring and combined native checks remain pending.

- Corrected construction source-review findings: invalid Assist targets and unlisted Build kinds retain prior follow state, and Pillbox object slit definitions retain the raw finite direction instead of normalizing it. Added the finite-angle boundary check; native proof remains pending.

- Added the source-only paid ordinary-construction provider: one canonical builder site identity, typed Build/Assist and normalized waiting orders, exact worker capture and ordered completion/repair. Rare accepted placements stage World, grid and observation/path caches before routes, share the immutable authored snapshot, and publish in place after all guards. Empty fire lists preserve lazy fog warming. Immediate Build/Assist clears prior retry failure rows only after a committed route; queued and rejected operations retain them. Repair now preflights every logged terrain layer and aggregate capacity before progress, story or health writes; existing raw fixture loaders retain numeric build identities. Original source recording covers 29 cases, 113 actions, 1,919 full steps and 2,013 snapshots. Real runner integration, independent final review and native checks remain pending; depot/coastal/cache/cancel lifecycle and Classic/World caller admission remain future work.
- Applied the published 40-minute CI job limit from PR #192 to AIR PR #188. Its prior run `38442565009` passed formatting and strict Clippy on all platforms before all three jobs exceeded 20 minutes during workspace tests; no assertion failure appears in the preserved logs. Remaining tests and release builds still require fresh completion. Runtime, gates and approved ABI 2 remain unchanged.

- Refreshed AIR PR #188 onto the landed server-provider main `a173dc7`, retaining unchanged AIR/core/tick code and canonical server provider bytes. Both additive documentation histories are preserved; fresh combined checks are required.

- Refreshed the published AIR and ordinary-tick frontier in PR #188 onto main `13a8d1f`, preserving checked aircraft, support, carrier and Default caller code. Retained both additive changelog histories and the approved ABI 2 header. No future ordered-event or construction code was imported; fresh platform checks cover the combined head.


- Verified the ordinary AIR/support caller on Mac arm64 at db3da8d: 56 final focused simulation debug tests, all 267 release workspace tests, strict Clippy, formatting and release FFI pass. The unchanged core's 57 debug passes remain attributed to 2d3b860. Independent hashed copies pass 38 debug and 38 release tests. Recorded both actual test dependency repairs and preserved their failing logs; the full-source AIR replay covers 10 traces and 4,972 steps. Logistics, unsupported aircraft weapons, later construction/event output, hosted platform checks and full room startup remain separate.

- Restored the verified coherent support recorder and fixture together after the AIR union retained an older ground-only fixture schema. The actual AIR runner's three debug tests now pass, but all eight support tests failed in setup because their restored factory requires the coherent `units` array. This repair copies the checked provider's original files exactly; runtime, guards, RNG and the separate ground full-step fixture are unchanged. The failed log and 35 preceding debug passes are retained; final combined proof remains pending.

- Clarified that the new prepared garrison exit provider serves manual Retreat only. Automatic retreat still uses its existing explicit garrison refusal; caller integration must not infer that capability or add manual follow clearing.

- Updated the movement parity note to the final source-only ground-order inventory: 28 cases, 48 commands, 30 full steps and 110 snapshots. GroundAttack caller and native proof remain pending.

- Corrected ordinary Retreat to select its nearest HQ after the prepared physical garrison exit, matching the source exit-before-home order. Reused the existing home selector and expanded the original source capture with the two-HQ witness. The same native replay now includes garrison exits and preserves the canonical timeline enum; native verification and the sole GroundAttack hook remain pending.

- Added genuine prepared garrison exits to ordinary ground Retreat. Existing actor sight replaces the original row once, group exits retain the first cached terrain/fog frame, and later routes see updated live actor poses. Publication keeps one validated source receipt and the existing retreat authority. A real warmed-cache group capture extends the unchanged earlier 26 cases to 27 cases, 47 commands, 29 full steps and 107 states; native verification and tick hookup remain pending.

- Resumed the paused ground-order lane. Independent source readback found that its convoy refusal guard treated optional canonical convoy state as a direct value; the guard now reads the existing Option without changing uncapped owned selection or refusal order. Added a focused guard for an owned convoy row beyond the ordinary troop cap, protecting follow, route requests and fog on refusal. Native verification remains pending.

- Paused ground-order implementation at the user's request and saved its native consumer draft. Source review repairs refuse missing selected control rows and active convoy Retreat before mutation, and stage direct Attack projection after target validation. The draft describes 23 command-prefix cases and 20 quiet full-step cases in both arrival orders; no Cargo or native execution ran. GroundAttack tick wiring, final repair review and the garrison Retreat observation overlay remain pending.

- Added a source-written ordinary ground Attack/Retreat provider to the single recorded queue. Attack keeps live target intent, eight waiting orders and admission anchors; accepted replacements cancel paid/shared work without refunds. Retreat reuses the canonical reset and clears live route retry failures. The unchanged JavaScript capture covers 26 cases, 44 commands, 28 full steps and 102 snapshots. Native replay and the sole tick hookup are pending; garrison retreat, mixed AIR groups and construction remain explicit limits.

- Normally joined the verified engineering baseline and source-reviewed AIR/carrier caller in a separate ground Attack/Retreat provider tree. Destroy, carrier and mass-project commands retain the single queue. The broader source union requires fresh native proof; frozen parents are unchanged.

- Correct the scuttling atomicity regression to use the recorded startup scene with two live owned units. The first engineering native check passed the orphan-membership guard, then found that the original selected scene contained only one owned unit before the actuator ran. Runtime and Source fixtures are unchanged; fresh combined gates remain pending.

- Converge the engineering replay with the three reviewed timeline test adapters. Preserve both parents' runtime, recorded Source fixtures and strict comparisons; fresh verification of this combined head is pending.

- Adapted the two remaining obsolete timeline test serializers after full release compilation found the mass-project helper still reading struct fields. A repository-wide audit also found the same access in the companion-tick helper. Both now serialize actual Conquest samples and explicitly refuse Territories. Runtime, fixtures and strict assertions are unchanged. The changed ground-support debug consumer passed at `0420c51`; no release tests ran there. Original checks reproduce seven mass-project cases (193 steps, 215 snapshots) and fifteen companion traces (506 steps). Fresh combined gates remain pending.

- Adapted the inherited ground-support test helper to the canonical timeline enum. Actual Conquest samples retain the original `{t, vp}` shape; Territories samples explicitly refuse in this Default/Conquest recorder. Runtime and Source fixtures are unchanged. The fresh `8f32198` check passed all 34 focused debug tests, then full release compilation found the obsolete struct-field accesses before any release tests ran. The unchanged original recorder reproduces 13 traces, 2,705 ticks and 153 checkpoints. Fresh release and strict gates remain pending.

- Add the complete original engineering snapshot replay to the selected-delivery/scuttle union: five cases, 481 actual ticks and 513 states. Runtime and frozen Source consumer bodies are retained; the coherent native cycle is pending.

- Converge real selected-recipient delivery with engineering projections and recorded scuttling. Preserve the exact shared compile fixes and original Source works-field fixture extension; this combined native proof is pending.

- Normally merged the source-reviewed Destroy actuator and closed both engineering replay tails. The consumer now retains all five unchanged source cases, 513 snapshots and 481 full steps, including dead-worker omission and actual retirement. Combined native verification remains pending.

- Require the engineering replay runner to return no outside environment effects before passing an empty effect batch to the snapshot collector. This protects the focused quiet scene boundary; native execution is pending.

- Normally merged the independently source-reviewed engineering snapshot collector into the separate replay consumer. Existing recorder and consumer bodies are unchanged; the combined native gate and scoped Destroy continuation remain pending.

- Corrected the engineering replay draft to retain the original snapshotFor fog reads. Its focused payload comparison still covers engineering rows; no native proof is claimed.

- Added a source-written engineering snapshot consumer using canonical staged actors, actual command admission, the single tick runner and recipient collectors. It covers 509 recorded states and 479 full ticks, preserves actual Default options and leaves the two unrepresented Destroy witnesses source-only. Native verification awaits the collector dependency and CI lease.

- Added an original-source engineering snapshot recorder with five cases, 481 full ticks and 1,539 recipient results. It records mixed project segment kinds, allied paid work, queued join anchors after project deletion, unrounded work coordinates, progress tails and dead-worker omission after an actual destroy command. Native replay remains pending.
- Add recorded Source scuttling through the canonical command path. Owned live non-riding selections get zero HP and an own-owner last hit, while work, controls and wallets stay unchanged until the next retirement phase. Preflight the complete selection before writes; add an atomic missing-metadata regression.

- Extended the original snapshot recorder's partial-field boundary to include the newly represented canonical `works` field. Fresh `244931d` native checks compiled and passed all four selected-delivery tests, then two older exact-key tests rejected that added field. Regenerated 219 partial results from unchanged pinned Source; every prior fixture byte remains identical after removing only the new recorded fields. Runtime and strict equality assertions are unchanged; fresh combined native proof remains pending.

- Fixed two inherited compile errors found by the fresh selected-delivery Vostro check at `4071c71`, before any tests ran. Snapshot admission now uses the canonical listed-project getter without exposing private state; the recovery fixture keeps one `actor_order: None`. Removed an unused snapshot test import. Source reanchor and a fresh combined native cycle remain pending.

- Normally merged the canonical engineering and common actor-admission prerequisite into selected delivery. Shared actor checks no longer project skipped private wallets; selected preflight owns those recipient-local checks. Preserved both parents' source fixtures and admission regressions. Combined source review and native proof remain pending.

- Added a selected-delivery regression for a skipped malformed private wallet. Global cache admission accepts the represented actor frame; only a selected recipient's private projection may reject it. The existing all-seat API still validates every private recipient. The shared actor helper now preserves that boundary; combined native proof remains pending.

- Added ordered selected-seat snapshot delivery. Empty selection bypasses caches and collectors; invalid or duplicate seats refuse before publication. Only selected seats collect terrain, fog and remembered lists, while skipped seats retain pending cells, outboxes, fog acknowledgments and wreck memory. The original room callback and full/omitted-mask collectors reproduce 11 actions with 16 recipient results. Native verification remains pending.

- Verified the normally merged quiet and active recipient snapshot consumers on Vostro Linux x86_64 at compiled `1ab2314`: 29 focused debug tests, all 215 locked/offline release workspace tests, strict Clippy, formatting and release FFI pass. Both the deferred receipt-action regression and quiet/active whole-admission guards pass. This evidence update preserves all tested Rust and harness files; transport and unsupported actor/mode projections remain separate.

- Keep common snapshot actor admission independent of unselected private wallets. Delivery preflight still validates every selected recipient before writes. Add an orphan project-membership regression proving no terrain, fog, list or receipt owner changes on refusal.

- Add real paid and shared engineering work to ordinary recipient snapshots: allied unrounded work rows, activity flags, digging progress, current plans and queued project anchors. Validate all canonical project/member/job bindings before delivery. Preserve quiet-frame refusal of active work; original Source replay and combined native verification are pending.
- Admit the actual typed Default alias in ordinary snapshots without rewriting mode state. Genuine mode objects remain refused. The invalid bare Dig flag test now checks canonical activity refusal.

- Combine the actual Default tick and typed snapshot prerequisites for active engineering recipient views. Preserve the single startup initialization, staged observer receipt and canonical unit/job owners; the combined native proof is pending.

- Replace inherited private queue access in the ordinary production-refusal test with public command count/boundary observations and a real enqueued Unsupported order. After the rejected tick, clear the restored production queue through its canonical reconcile API and verify the same recorded key receives its Unsupported denial on the next successful tick. Keep the original Source failure fixture and all preclock state, RNG, fault and event assertions. No runtime or guard changes; native verification remains pending.

- Correct the ordinary research replay's capability assertion to require Production to remain unavailable while Research is connected. Keep every complete Source projection, phase/order check, immediate-birth comparison and ordinary nonempty-queue refusal. This matches the bounded caller integration; queued World/Classic training and broader production actuation remain separate. No runtime or original fixture changes, and no native validation is claimed for this consumer successor.

- Recorded four complete original ordinary tick traces with 2,429 steps, 4,810 research observations, seven commands and two immediate recruitment births. Added an actual-runner consumer and two original restored-queue failure witnesses. Observed and unobserved Source replay agree; native execution awaits the sole tick owner's research hookup. Retained unsupported restored queues rather than inventing a Conquest mode object.

- Added read-only admission for canonical research and live-building production phases, including actual World context, foreign queue rows and prospective numeric overflow. Ordinary Conquest keeps immediate purchases and refuses nonempty restored training queues. World queued AIR and logistics publication remain unsupported. Training publication also checks the canonical Aviation and reserve owners before using an ID. Full tick hookup and native proof are pending.
- Added a separate paired caller oracle for the same five legacy-trigger maps. It applies the declared seed 123 and wind before the first original `sim.step`, records actual per-seat `snapshotFor.falling` rows across 21 complete-step checkpoints, and retains the prior projection traces and failure prefix exactly. The Great Bridge checkpoint preserves all 516 structural rows and confirms 84 failed bridge sections at zero HP. The pinned x64 regeneration and original-field retention checks pass; native comparison remains pending.

- Added recorder assertions for the exact Great Bridge structure list at tick 8400: 84 bridge sections begin intact at 2,400 HP and finish failed at 0 HP. The pinned x64 source fixture remains byte-identical after regeneration.

- Extended the pinned x64 complete-step oracle with an observed legacy phase timeline. It records actual Say, Destroy callback and emitted-shot order, support cooldowns at scenario entry, and wind state before and after living weather; the Great Bridge witness confirms cooldown advancement precedes scenario actions and weather advances afterward.

- Added an isolated legacy-trigger runtime provider for source-ordered public Say and canonical Destroy damage. Destroy uses the shared World/Combat damage owner and emits committed effects as they occur; LastHit stays in canonical combat history. Say validation now rejects noncanonical or unsafe execution IDs, and match preflight bounds captured point owners to the actual commander slots. The x64 pinned-source recorder captures independent falling-body inputs and Great Bridge structural section HP/state before and after tick 8400. Native compilation and the sole tick/recipient integration are pending.

- Recorded four complete original ordinary tick traces with 2,429 steps, 4,810 research observations, seven commands and two immediate recruitment births. Added an actual-runner consumer and two original restored-queue failure witnesses. Observed and unobserved Source replay agree; native execution awaits the sole tick owner's research hookup. Retained unsupported restored queues rather than inventing a Conquest mode object.

- Added read-only admission for canonical research and live-building production phases, including actual World context, foreign queue rows and prospective numeric overflow. Ordinary Conquest keeps immediate purchases and refuses nonempty restored training queues. World queued AIR and logistics publication remain unsupported. Training publication also checks the canonical Aviation and reserve owners before using an ID. Full tick hookup and native proof are pending.

- Prepared a separate normal union of frozen ordered-event PR #194 and the consolidated original-source frontier `dfcc0bf`. Preserved the one TickEvent/TickFailure result, producer emission sinks, original World component bodies, approved ABI 2 and the optimized test profile with debug assertions and overflow checks. Migrated the inherited quiet engineering consumer to require empty owned events, and report accepted recipient traffic once rather than unavailable. Published parents remain unchanged; exact union source review and the full optimized native cycle are pending.

- Retained the newly published AIR frontier by normal merge so the event closure has one accepted parent instead of a misleading crisscross comparison. Runtime, event source fixtures and the approved ABI 2 header are unchanged; exact combined platform checks remain pending.

- Verified ordered tick outputs on the Mac (arm64): 105 focused debug tests and all 270 release workspace tests pass at `625705e`; final strict Clippy, formatting and release FFI pass at the annotation-only `ad90eac`. Independent hashed copies pass 105 tests in each profile. Three original complete traces reproduce 375 steps and 103 chronological shots, including real launch/route-failure and section/later-origin failure witnesses. The publication closure normally retains current main, approved ABI 2 and the central 40-minute CI budget; its fresh combined platform and host checks remain separate from the earlier ABI 1 branch library proof.

- Normally incorporated the current main server-helper frontier into the ordered-event closure. Core event code and fixtures remain unchanged; complete combined platform verification is pending, and component evidence does not establish an attached room loop.

- Normally joined the published AIR parent and approved ABI 2 ancestry into a separate ordered-event closure. Core event bodies and original fixtures remain the verified event predecessor; the combined publication head awaits fresh platform checks. The earlier event static-library result remains ABI 1 branch evidence, not ABI 2 consumer proof.

- Converge real selected-recipient delivery with engineering projections and recorded scuttling. Preserve the exact shared compile fixes and original Source works-field fixture extension; this combined native proof is pending.

- Normally merged the source-reviewed Destroy actuator and closed both engineering replay tails. The consumer now retains all five unchanged source cases, 513 snapshots and 481 full steps, including dead-worker omission and actual retirement. Combined native verification remains pending.

- Require the engineering replay runner to return no outside environment effects before passing an empty effect batch to the snapshot collector. This protects the focused quiet scene boundary; native execution is pending.

- Normally merged the independently source-reviewed engineering snapshot collector into the separate replay consumer. Existing recorder and consumer bodies are unchanged; the combined native gate and scoped Destroy continuation remain pending.

- Corrected the engineering replay draft to retain the original snapshotFor fog reads. Its focused payload comparison still covers engineering rows; no native proof is claimed.

- Added a source-written engineering snapshot consumer using canonical staged actors, actual command admission, the single tick runner and recipient collectors. It covers 509 recorded states and 479 full ticks, preserves actual Default options and leaves the two unrepresented Destroy witnesses source-only. Native verification awaits the collector dependency and CI lease.

- Added an original-source engineering snapshot recorder with five cases, 481 full ticks and 1,539 recipient results. It records mixed project segment kinds, allied paid work, queued join anchors after project deletion, unrounded work coordinates, progress tails and dead-worker omission after an actual destroy command. Native replay remains pending.
- Add recorded Source scuttling through the canonical command path. Owned live non-riding selections get zero HP and an own-owner last hit, while work, controls and wallets stay unchanged until the next retirement phase. Preflight the complete selection before writes; add an atomic missing-metadata regression.

- Extended the original snapshot recorder's partial-field boundary to include the newly represented canonical `works` field. Fresh `244931d` native checks compiled and passed all four selected-delivery tests, then two older exact-key tests rejected that added field. Regenerated 219 partial results from unchanged pinned Source; every prior fixture byte remains identical after removing only the new recorded fields. Runtime and strict equality assertions are unchanged; fresh combined native proof remains pending.

- Fixed two inherited compile errors found by the fresh selected-delivery Vostro check at `4071c71`, before any tests ran. Snapshot admission now uses the canonical listed-project getter without exposing private state; the recovery fixture keeps one `actor_order: None`. Removed an unused snapshot test import. Source reanchor and a fresh combined native cycle remain pending.

- Normally merged the canonical engineering and common actor-admission prerequisite into selected delivery. Shared actor checks no longer project skipped private wallets; selected preflight owns those recipient-local checks. Preserved both parents' source fixtures and admission regressions. Combined source review and native proof remain pending.

- Added a selected-delivery regression for a skipped malformed private wallet. Global cache admission accepts the represented actor frame; only a selected recipient's private projection may reject it. The existing all-seat API still validates every private recipient. The shared actor helper now preserves that boundary; combined native proof remains pending.

- Added ordered selected-seat snapshot delivery. Empty selection bypasses caches and collectors; invalid or duplicate seats refuse before publication. Only selected seats collect terrain, fog and remembered lists, while skipped seats retain pending cells, outboxes, fog acknowledgments and wreck memory. The original room callback and full/omitted-mask collectors reproduce 11 actions with 16 recipient results. Native verification remains pending.

- Verified the normally merged quiet and active recipient snapshot consumers on Vostro Linux x86_64 at compiled `1ab2314`: 29 focused debug tests, all 215 locked/offline release workspace tests, strict Clippy, formatting and release FFI pass. Both the deferred receipt-action regression and quiet/active whole-admission guards pass. This evidence update preserves all tested Rust and harness files; transport and unsupported actor/mode projections remain separate.

- Keep common snapshot actor admission independent of unselected private wallets. Delivery preflight still validates every selected recipient before writes. Add an orphan project-membership regression proving no terrain, fog, list or receipt owner changes on refusal.

- Add real paid and shared engineering work to ordinary recipient snapshots: allied unrounded work rows, activity flags, digging progress, current plans and queued project anchors. Validate all canonical project/member/job bindings before delivery. Preserve quiet-frame refusal of active work; original Source replay and combined native verification are pending.
- Admit the actual typed Default alias in ordinary snapshots without rewriting mode state. Genuine mode objects remain refused. The invalid bare Dig flag test now checks canonical activity refusal.

- Combine the actual Default tick and typed snapshot prerequisites for active engineering recipient views. Preserve the single startup initialization, staged observer receipt and canonical unit/job owners; the combined native proof is pending.

- Marked the shared aircraft component snapshot wrapper as intentionally unused by the detached-event runner test, fixing its strict-lint failure after all 105 focused debug tests and 270 release workspace tests passed at `625705e`. The annotation changes no helper body, runtime, input or fixture. Final lint, formatting and release FFI checks remain pending; the original failure is preserved.

- Resumed the ordered tick output checkpoint with direct producer emission sinks, per-command dispatch observers and one caller-owned failure payload. Committed section, blast, burn and retirement effects remain available when a later operation fails; removal facts and completed wreck/bounty/lifecycle prefixes are reported separately. The new unchanged-source replay covers 3 complete traces, 375 steps and 103 chronological shots across firing, ground support, aircraft AA and late fire damage. Native compilation, failure regressions and host integration are pending; frozen AIR evidence and original fixtures are preserved.

- Checkpointed unverified ordered tick output work at the user's pause. A transient TickEvent sequence and TickFailure payload are written, with AIR, ground-support and operative consumer migrations; no compile, native test or complete mixed-event Source replay has run for this branch. The late-failure ownership regression, per-command observer hooks, host bridge and complete emission-order audit are unfinished. Existing AIR proof and original fixtures remain preserved; this checkpoint is not integration-ready.
- Added an optimized CI test profile with debug assertions and integer overflow checks retained. The same whole workspace test command uses that profile on Linux, Windows and macOS; formatting, strict all-target Clippy, release FFI and Linux C replay gates stay intact. On the Mac with two build jobs, all 362 tests passed in 491.76 seconds including new-profile compilation; executed test names matched the prior 362-test suite exactly. All 90 test executables report debug assertions and overflow checks enabled. Formatting, strict Clippy and release FFI also passed.

- Joined the frozen World commander metadata provider, preserving its commander privacy filters and all-team cache rebinding after successful receipt. Migrated its pending-drop context to canonical Game strike timing and retained explicit malformed-row refusal. Extended the existing warmed-cache refusal witness without changing the original fixture. Updated stale ABI 2 status text to the verified merged six-call scope; broader contracts and Unreal adoption remain pending. Final combined gates remain pending.

- Joined the frozen ordinary withdrawal provider into the consolidated candidate. Preserved staged startup and recipient receipts, combined paid-work cancellation with accepted-route failure reset, and retained canonical convoy metadata initialization, fresh-ID guards and retirement cleanup. The bounded provider is not whole-tick withdrawal scheduling; final combined verification remains pending.

- Joined the frozen original commander and Cover provider into the consolidated candidate. Kept modern routing receipts, startup and all existing command variants, and migrated Cover and staged Buy to the current environment-bound publication API. The original recorder now verifies 93 traces and 344 steps, preserving every prior value from both command fixtures while recording both Cover work and movement results. Native integration checks remain pending; newer human policy work is excluded.

- Refreshed the consolidated candidate onto main `8f27227`, including the freshly verified recipient traffic provider and reviewed 40-minute workflow. The normal merge preserved source without conflicts and retained both evidence histories; combined native and platform checks remain pending.

- Updated the integrated AIR test serializers for the canonical Conquest timeline enum, retaining exact fixture fields and refusing Territories samples. Preserved the support projector's invalid-owner assertion and tested the earlier canonical routing refusal separately. The preceding core run passed 68 tests and failed this changed-boundary assertion; hosted Clippy found the older timeline accesses before tests. Runtime and fixture values are unchanged; final verification is pending.

- Fixed the consolidated candidate's first compile failures: the ordinary snapshot now reads verified ground strikes from canonical Game timing, and World route retention receives its current environment owner. Migrated existing snapshot tests without changing their fixture values and added atomic refusal checks for unrepresented strike rows. The initial native and hosted checks failed before tests; repaired verification is pending.

- Joined the frozen AIR, server and World frontiers in one main candidate. Preserved canonical startup, commands, recipient receipts and typed World endings while resolving older shared routing definitions. Combined native and platform checks remain pending; the World envelope and FPS milestone stay deferred.

- Combined the frozen AIR and server frontiers, retaining Destroy with carrier and aircraft commands, and one startup path with canonical aviation state. Combined native checks remain pending.
- Converged World PR #191 with latest main `a173dc7` and its verified server timing/delivery primitives while retaining the reviewed 40-minute CI limit. Conflicts were additive evidence documents only; World core, simtest and ABI 2 source remain unchanged. Fresh combined platform gates are pending.

- Incorporated the reviewed 40-minute Rust workflow limit into the World frontier after the 20-minute hosted run timed out while tests progressed. Runtime and tests stay unchanged; fresh checks must finish on the combined head.

- Consolidated the verified World provider frontier in PR #191 onto main `13a8d1f`, preserving all World core and test bytes and the approved ABI 2 header. Resolved only additive changelog history; the broader prerequisite stack and its remaining World runner limits are explicit. Fresh combined-head platform checks are pending.

- Verified the canonical World continuation provider at `e84ed4b`: all 37 affected debug tests and 214 locked release workspace tests pass, with strict Clippy, formatting and release FFI. Original checks cover six closing scenes with 12 transition pairs and the unchanged playing-state split. No repairs were needed; the sole World controller and server ending hold remain separate.

- Clarified that the existing convoy call takes an explicit decided argument, which the sole runner must derive from its canonical finish at that source site. No runtime or fixture change.

- Compare continuing World phases with six original-source closing scenes and 12 tail transitions, including recapture with old timestamps, relocated homes, depot payments, ordered elimination and frozen terminal history. Add malformed terminal, incomplete current-order and late fort atomic checks. Independent review caught a zero-ID actor guard bypass after finish; the shared validator now rejects it before either phase publishes. Native checks are pending. Documented the sole runner's final captured/current tail contract and the original convoy guard.

- Allow the same bounded World income and region phases to continue after a valid canonical finish. Admission validates terminal metadata, reveal and clock provenance; region captures leave timestamps and story frozen while income, homes and administrative elimination continue. Replaced the old finished-phase refusal test with first-result and story preservation. Original closing-phase comparison and native proof are pending.

- Clarified that the new split World phase fixture leaves the existing controller fixture unchanged. Runtime and checked test bytes are unchanged.

- Verified the split World phase provider at `4ba02e9`: all 34 affected debug tests and 211 locked release workspace tests pass, with strict Clippy, formatting and release FFI. Six original scenes compare 20 final captured objects. No repairs were needed; full World ticking, convoy execution and historical retirement tracking remain separate.

- Added a pinned original-source comparison for the split World phases: six restored scenes and 20 captured objects cover final health after removal, current depot payments, an intervening birth and current-order elimination. Three native tests protect those outputs and phase refusal atomicity; native execution is pending. The existing seven-trace World tick fixture remains unchanged.

- Split bounded World income from current region, elimination and finish publication. Income accepts explicit final captured or retired unit facts in source order; current depots remain authoritative, and existing combined wrappers retain their transaction. Source replay and native proof are pending.

- Converged the verified metadata cache correction with main `a173dc7` and its checked server timing/delivery providers. Only additive evidence docs conflicted; metadata/core/simtest/ABI bytes remain unchanged from the repaired native proof. Fresh combined platform gates are pending.

- Incorporated the reviewed 40-minute full-suite workflow limit into the verified metadata frontier. No runtime or test changes; fresh platform checks retain the entire suite.

- Independently reran both copied release metadata tests from `b536f46`: 2 passed, with binary/log hashes and all 11 debug and 233 release results verified. Runtime and original fixtures are unchanged.

- Verified the World metadata warm-cache correction at `b536f46`: all 11 affected debug tests and 233 locked release workspace tests pass, with strict Clippy, formatting and release FFI. No repairs were needed. Source comparison covers 12 scenes, 182 actions, 37 captures and 14 routes; an independent copied release rerun passes both metadata tests; fresh platform checks remain separate.

- Fixed World metadata publication losing prewarmed path-cache terrain identities when its accepted component copy moves team buffers. Rebind every existing team through the canonical path/vehicle helper only after all fallible checks. Added one original-source owner/peer route-history trace, bringing the oracle to 12 scenes, 182 actions, 37 captures and 14 exact route queries, plus a late-refusal buffer/memory/history witness. Native checks are pending.

- Refreshed the bounded World commander metadata stack in PR #182 onto main `13a8d1f`, preserving its checked core/test bytes and the approved ABI 2 header. Resolved only additive changelog history. Commander knowledge filters retain their source scope; fresh combined-head platform checks and warm-route cache identity integration remain separate evidence.

- Clarify the World metadata documentation's admission order: wreck display validation and the staged collector/selectors all complete before publication. Runtime and fixtures remain identical to verified `2471c2c`.

- Verify the single-commander World metadata producer on Mac: every 228 locked release workspace test, strict Clippy, formatting and release FFI pass at final code `2471c2c`. Eight preliminary debug tests passed at runtime-identical `b0ee319`, then the affected retention test passed at `88dd548`. Independent source and copied-binary review covers 11 original scenes, 153 actions and 34 captures. Complete World envelopes and fresh platform CI remain pending.

- Separate the independent optional region name/kind serializer branches after strict Clippy flagged their same-line formatting. Both fields still emit independently. The preceding head passed every locked release workspace test; final formatter-successor gates follow.

- Adapt the existing route-retention test's prepared publication call to the required immutable Environment argument. All eight metadata/memory/list debug tests passed on the preceding runtime-identical head; the retention target stopped at this test-call compile error. Final native gates continue on the repaired test head.

- Repair the first fresh World metadata compile: the existing World region retention caller and its test now borrow the sole canonical Environment owner required by the recipient context. No retention or selector algorithm changes. The preceding head compiled no tests; combined native gates require this successor.

- Fix the new World panel's station presence after independent source review: absent or source-falsy authored rails omit the field, while present empty rails emit an empty list. Add six original-reader cases; the fixture now contains 11 scenes, 153 actions and 34 captures. Native execution remains pending.

- Add an internal single-commander World metadata read over canonical team memory: known geography, regions/home, population/recovery, stations and observed wreck/mine/node lists. All projections stage before journal/memory publication, without draining terrain cursors. Five original-source scenes record 147 actions and 28 captures; native proof is pending. Complete World envelopes, spectators and transport remain separate.

- Prepare a separate World recipient metadata branch by joining checked World administrative state with the reviewed canonical recipient-list providers. No new metadata producer or combined native acceptance is claimed yet.

- Verified bounded World administrative elimination on final code `d52a285`: all 208 locked release workspace tests, strict Clippy, formatting and release FFI pass. Earlier runtime-identical code passed 46 affected debug tests. Six original transitions remain unchanged, including the controlled dead fighter, actual collateral and debris overflow. World tick, fort seizure, logistics, riders/cargo and shared work remain outside this phase.

- Formatted the inherited finish/story provider and three phase comparison tests after the strict format check. All 208 locked release workspace tests and strict Clippy passed at the preceding source; final formatted-source gates follow.

- Converged the existing test-only observer wetness projection repair after the World elimination release gate found JSON `0.0` versus `0` and an unused import. The 46 affected debug tests passed at the preceding head; release and strict final gates require the repaired source.

- Fixed the first native World elimination fixture setup failure by restoring its original dead fighter through the reviewed pure AIR field constructor. Ordinary AIR refusal and the six source cases stay intact; the unused native Base normalization is explicit. The preceding head passed 35 affected debug tests; final release and strict gates remain pending. Formatted the shared fixture helper before those gates.

- Exposed the existing physical aircraft field initializer through an explicit pure constructor for controlled scene restoration. It shares ordinary defaults once, preserves ordinary UnsupportedAir and does not create sortie metadata or admit World flight. The World elimination source's restored dead fighter has no air object; the consumer may normalize only that unused physical field to native Base while preserving kind, ID, owner, HP and pose. Constructor source review and native execution remain pending; no World startup, mission, movement or weapon support is added.

- Fix native fixture compilation by retaining three route queries while their borrowed navigation views are read. Use the explicit World effect adapter in elimination comparisons, and scope the shared sorting helper lint to that one test helper.

- Fix the first native World elimination compile: observation receipts retain canonical `u32` footprint indices, and staged sight validates their checked conversion to bounded terrain indices. No cell data or observation ordering changes.

- Restore explicit flat source/native scene terrain before registering elimination fixtures. This prevents unrelated bootstrap geometry from contaminating debris comparisons when the transition harness does not claim matched startup random streams.

- Warm real World route memory before rollback witnesses and preserve remembered rows, route buffers, versions, fire/bunker and wreck views on refusal. Assert the nonfinite story failure reaches its named post-wreck finish guard.

- Add a local-defender garrison to the actual World collapse oracle. Its canonical actor and damaged survivor remain present; the test uses an explicit source-only owner adapter for the internal sentinel, without adding a transport or ordinary-owner fallback.

- Refuse selected mass-work and construction activity when only Boolean projections exist in this ancestry. Their canonical project membership cleanup remains with the later owner; add atomic refusal witnesses instead of silently dropping unrepresented work.

- Include a registered building whose current HP is negative in the ordered wreck oracle, proving administrative removal still runs its wreck path regardless of current health.

- Extend administrative cleanup proof with an actual paid trench job and assert its descriptor is canceled without restoring the charged wallet.

- Seed an actual logged terrain mutation in the recipient draft guard regression, so acknowledgement changes a real pending index rather than an empty set.

- Document the bounded World elimination API, ephemeral staging tradeoff, owner cleanup and exact exclusions. Strengthen metadata proof with real charged production queues, a preserved survivor queue/control and an imported source-compared active flight; native execution remains pending.

- Record six original World elimination transitions, including already-out armies, allied order, signed health, later-unit garrison eviction, building/depot cleanup and real 97-section debris overflow. Add native exact transition/effect/row and late-error rollback assertions; native execution remains pending.

- Validate every source terrain-array shape before staged wreck calls, preventing malformed optional arrays from panicking before the later publication guard. Add draft cursor/revision refusal and allocation-preserving publication regressions, plus paid-work and rider admission checks.

- Restore the complete World provider, design and changelog alongside additive observation APIs after a conflict resolver dropped existing bodies.

- Add an explicit complete-live-order World region phase that stages actual administrative deletion and building wrecks before publishing wallets, homes, terrain, retained route facts and finish. The existing capture-only wrapper keeps its elimination refusal.


- Bind administrative World drafts to journal trims, recipient pending cursors and terrain revisions, preventing stale draft publication from restoring those ledgers.

- Wrote ordered World elimination preparation over ephemeral drafts: delete all selected units regardless of health, wreck buildings immediately, stage collapse effects and final removed snapshots, clear only matching depots, and retain active-flight combat sources. Metadata cleanup uses owner-approved non-refunding hooks. The phase caller, original fixtures and native checks follow.

- Integrated source-only canonical ability, recovery and field-work metadata into the elimination consumer, preserving the shared startup shell and one per-unit metadata initialization. These owner-approved rows can now retire without paid-work refunds; combined native validation is pending.

- Integrated the source-only shared post-wreck finish facts API into the separate World elimination branch. It validates complete survivor/removal coverage and prepares source samples before any canonical wreck publication; native acceptance remains pending.

- Added internal ephemeral World publication drafts and maintained-grid copies for the approved administrative elimination boundary. Publication preserves authoritative terrain allocations, initial geography and ordered mutation history. No live elimination caller or native verification is claimed yet.

- Prepared the World elimination branch with the shared finish successor and checked firing/supply dependencies. Preserved the shared skirmish completion helper, initializing ordinary Conquest logistics after recipient setup and retaining World-only refusal. The new combined ancestry awaits native checks.
- Tightened the World key/ID regression to reproduce the actual admitted witness: staged claims now match the malformed value ID while the canonical map key stays unchanged. This protects the identity correction rather than an unrelated missing-ID refusal.

- Corrected the prepared World survivor guard after independent review found that malformed canonical map keys could disagree with unit IDs. Nonzero key/ID binding now validates before facts construction, with atomic malformed-ID regressions. Native proof remains pending.

- Converged verified Assault finish ancestry into the separate World facts successor, preserving World and staged-survivor sampling behavior. The shared validation style repair is retained; World combined native proof remains pending.

- Verified shared finish and the explicit Assault timer/bunker phase: 17 affected debug tests and all 165 locked release workspace tests pass, along with strict workspace Clippy, formatting and release FFI. The original recorder retains 11 traces and 22 phases, with 20 represented checkpoints and two neutral-actor refusals. Full Assault ticking, server admission and three-platform CI remain pending.

- Collapsed the shared finish validation condition after strict Clippy flagged its nested form during the first native gates. Validation order and outcome are unchanged.

- Formatted the independently reviewed Assault finish and actor-rejection checkpoint with the pinned workspace formatter before its scheduled native gates. Source behavior and original fixtures are unchanged; native verification is in progress.

- Added owned World finish preparation from exact staged post-wreck survivors and ordered removals. Complete unit coverage, unchanged owners/kinds and finite HP validate before any canonical publication; final samples use the existing shared timeline. The original recorder now includes actual Map deletion order and surviving HP/kind facts for the elimination consumer. Native checks and complete elimination/wreck integration remain pending.

- Converged the World finish successor with the region provider's verified final ancestry. Provider changes since its import repair are declaration formatting and evidence prose; its runtime body is unchanged. The successor still needs its own combined native proof.

- Joined the independently reviewed narrow Assault actor correction into the World finish successor ancestry. The shared guard and retained source observations were already identical; runtime behavior is unchanged and combined native checks remain pending.

- Tightened the shared sample actor guard after independent review: the hidden local-defender sentinel is accepted only in World. The controlled Assault neutral-bunker source trace remains recorded but is explicitly outside represented native actors; its native checks now require atomic refusal. A malformed-actor regression protects the ordinary publication boundary. Valid commander behavior is unchanged; native checks remain pending.

- Incorporated the World provider's first native test import repair into the extracted shared scene fixture, using the actual world-map module for WorldMapInput. Runtime behavior is unchanged; combined native checks remain pending.

- Enabled eligible World endings through canonical Match finish, story, timeline and reveal after staged region capture, income and home updates. Territory thresholds take priority over last-nation victory; draws and the first region captured this tick use source location rules. An actual-constructor JavaScript recorder covers 15 traces and 16 phases on Huge and Massive maps, and three earlier finish-refusal fixtures now test acceptance. Fort/gate seizure, owned-army/building removal and retired tick facts still reject the whole operation before mutation; native checks are pending the managed slot.

- Integrated the immutable World region and memory provider into the separate canonical World finish branch, preserving its capture, income, home and unsupported-side-effect preflights. Shared World finish implementation and native verification remain pending.
- Corrected Assault finish's shared sample actor guard after independent review: the hidden local-defender sentinel belongs only to World. The original controlled neutral-bunker observation is retained as unrepresented, with sampler and late-phase atomic refusal checks plus a malformed-actor regression. Ordinary commander outcomes are unchanged; no full neutral-actor parity is claimed, and native checks remain pending.

- Shared canonical finish, end reasons and typed source timeline between Conquest and explicit Assault. Assault's late phase now subtracts elapsed simulation time, prioritizes loss of all living bunkers over timer expiry, records a draw when no attacker exists, and freezes its first result and clock. Existing story callbacks and internal results use the same Match state for Assault; generic ticking and other mode actuators remain unsupported. An unchanged-source recorder covers 11 Assault traces and 22 phases; native verification is pending the scheduled build slot.

- Verified the final Assault/World/canonical Match union: 43 original-source starts and 702 units compare deployment, legacy trigger state, combat/firing defaults, control and production rows, terrain logs and structures. All 162 locked release workspace tests, focused debug regressions, strict Clippy, formatting and release FFI pass. The original five-map legacy-trigger rejection and two Clippy style errors found during checks were corrected; full Assault runtime and three-platform CI remain pending.

- Converged Assault startup with the verified World/canonical Match dependency head. Shared publication and final startup initialize existing combat/firing metadata once; recipient routing retains its Conquest guard, and Assault deployment order and filtered capture timestamps remain unchanged. Final combined verification is pending.

- Fixed an overbroad Assault admission guard found by its first native test run: five authored maps with legacy timed triggers now retain the shared scenario state. The original recorder also compares that state; newer authored scenarios remain explicitly unsupported.

- Integrated the coordinated mode-aware control initializer and World usage into Assault prerequisites. Ordinary deployment uses the shared ability-cost policy without enabling mode tick dispatch. Native combined verification remains pending.

- Brought the proven World rail annotation/inference repair and coordinated region accessors into the Assault prerequisite chain, retaining its explicit startup profile and canonical story fields. Combined native checks remain pending.

- Added an explicit Assault startup constructor and canonical defender, attacker, clock and bunker-count state. It normalizes attacker teams, cycles reserved defender spawns, drops VP-only objectives with remapped prerequisites, builds ordered trenches, sandbags, command bunkers and flak before ordinary bases, and preserves source MP and army/weather choices. A pinned original-JavaScript recorder covers 43 starts and 702 units on all 33 authored maps and six synthetic terrains. Focused debug checks, all 162 locked release workspace tests, strict Clippy, formatting and release FFI pass. Generic startup and Conquest phases still refuse Assault; Assault tick, recruitment, finish, scenarios and server delivery remain unfinished.

- Integrated the reviewed explicit World startup feature ancestry into the isolated Assault branch so both mode-specific constructors share one startup plan and publication policy. Combined native verification remains pending.

- Integrated the reviewed shared unit-publication prerequisite into the isolated Assault startup branch, preserving canonical story state and existing recruitment callers. Assault implementation and combined native verification remain pending.

- Replaced capture-only match accounting with the canonical seven source story counters, checked event callbacks and an internal Conquest result projection. Captures use the same state as death, spending/refund, built, support and plane-down callbacks. Prepared updates let recruitment publish story changes infallibly after a checked wallet commit. Seven original-JavaScript traces cover 42 actions, with source death attribution, fallen positions, signed refunds, result rounding and winner gating. Four focused story tests pass in debug and release; finish, point-income and startup tests, strict workspace Clippy and formatting also pass. Full event-site wiring and result transport remain unfinished; no damage-total statistic, dedup rule or wire/ABI field was added.

- Added the native Match Conquest victory phase and finish bookkeeping: team VP in slot order, latest still-held capture location, 0.1 m end rounding, first-winner preservation, reveal and exact Conquest timeline fields. Canonical point accounting now freezes VP and capture story counts after the winner while ownership and manpower can continue. Three focused tests compare 12 original-JavaScript traces (24 assembled-match checkpoints) and invalid-state atomicity; existing startup and point-income tests pass. Other modes, command refusal, remaining story counters, result transport and the full battle loop remain unfinished.
- Added a bounded World startup constructor with canonical home ownership, wallets, HQs, local defenders, fortifications, resource nodes, empty production and rail state, and actual initial visibility. The shared unit factory preserves source order and canonical guard controls; generator random history is retained. Five original-source records cover 2,761 units. Native checks are pending. Logistics-enabled startup, World terrain memory, mode tick phases, commands, trains and server hosting remain explicit boundaries.
- Verified the bounded World region phase: nine affected debug tests and all 167 locked release workspace tests pass, alongside strict Clippy, formatting, release FFI and 20 original-source traces with 39 transitions. Independent source/oracle review and a copied release-binary replay are clear. Fort seizure, army removal, World finish, logistics and the full World tick remain separate.

- Sorted the additive World module declarations with the pinned formatter after the strict check found their order. The 167 release workspace tests and strict Clippy already pass; the format and FFI gates follow on this formatting-only correction.

- Corrected the World region test import to the canonical world-map typed input module after the first native compile. No phase behavior changed.

- Integrated the checked World recipient-memory dependency into the live-region branch, preserving its sole memory owner, journal reset and private region projection alongside canonical lock and capture-time fields. Combined native checks are queued.

- Added an original World nations-finish transition to the region phase oracle, proving its atomic refusal separately from World-share and draw finishes. The expanded recorder covers 20 traces and 39 transitions; native checks remain queued.

- Recorded 19 original World capture/income traces with 38 transitions and added native comparison, current-depot and atomic-error tests. Independent source/oracle review passes; native verification is queued. Documented retained tick facts and the unsupported fort, elimination and finish consequences.

- Corrected the live region and relocated home coordinates to the source's cell centers after independent source review caught the missing half-cell offset, before fixture or native acceptance.

- Wrote the bounded authoritative World income and capture actuator, using canonical wallets and region state with source production locks, live infantry order, capture story and home relocation. Unsupported fort seizure, army elimination and World finishes reject before publishing any phase changes. The full World tick remains refused; source oracle and native verification follow.

- Added canonical World region lock and capture-time fields, preserving the recipient producer's contested field. Added explicit current depot facts for income so tick-list upkeep and live node payments can use their distinct source views. Native checks are pending in the shared Cargo queue.
- Integrated canonical ability and recovery state with checked World startup, memory and ground supply. World publication now initializes all four combat, firing, ability and recovery metadata owners, with fresh-identity preflight before insertion; final combined native checks are pending.

- Integrated the typed ability-flight launcher with checked World startup, recipient memory and ground supply ancestry. Both source implementations and their publication guards are retained; final combined native validation is pending.

- Restored the World-only logistics preflight lost while integrating the Conquest supply adapter. Ordinary Conquest still initializes logistics; World rejects it before creating state, as the existing startup regression requires.

- Integrated the ground supply adapter with checked World startup and memory. World keeps empty convoy/network defaults and its explicit logistics refusal. Final combined checks pass: six affected debug tests, all 177 locked release workspace tests, strict workspace Clippy, formatting and release FFI.

- Added canonical ordinary-Conquest ground supply, real safe convoy routes and physical handoff. Native comparisons pass for 233 networks, 39,839 refill rates, 468 routes, 324 handoffs, 63 logistics constructors with 663 reserve records, and three original-hook runtime traces (873 phases, 72 checkpoints). Fourteen affected debug tests and all 137 release workspace tests pass. Independent review fixed route-clear identity changes, invalid initialization publication, lazy recipient reads and ordered danger-view updates. The 468-route source fixture alternates ordinary and danger searches; those searches now retain separate graph caches. Immediate route searches publish endpoint and failure-reset effects, while queued projected searches leave live metadata intact. Timestamp and retry fixtures compare float bits. Fixed merged command/routing exports and fixture fields, and replaced test slice copies after strict Clippy feedback. Actual runtime traces include Move, two waiting destinations, Stop, Resume, support spending and three convoy deaths. Forced withdrawal, World supply and the complete tick remain separate. Stack convergence removes only duplicate predecessor descriptions.

- Integrated World memory with the canonical command, firing and reaction startup ancestry. Memory journal defaults and bounded World observation behavior are retained. Final local checks pass: 24 focused debug tests, 170 locked release workspace tests, strict Clippy, formatting and release FFI; hosted platform checks remain pending.
- Reused the World memory terrain-binding check before preparing removed cached-unit facts. Independent source review found same-sized foreign memory could otherwise be accepted; a matching-ID two-World rejection test protects the original memory and route allocations.

- Recorded two original World recipient views holding two removed cached unit objects. Added focused retention drop, invalid-final-fact and success tests that preserve route allocation identities and World ledgers. Original x64 recorder equality passes; native execution remains pending.

- Added prepared World cached-unit retention for ordered removal transactions. The guard validates current IDs/owners/kinds and finite final HP/pose, then updates only matching cached rows after deletion. Drop preserves memory, route buffers, visibility and cursors; elimination/wreck integration and native checks remain pending.
- Matched JavaScript JSON number spelling for endpoint wetness values in the shared birth replay projection and removed an unused test import. The first replay otherwise matched the cold-birth view exactly.

- Corrected staged-observer cell validation and source fingerprints to use the canonical unit footprint index type. The first native compile exposed two integer-type mismatches.

- Added a fourth original World birth case with a different team’s warmed vehicle history, four accepted prebirth changes and a postbirth reroute. The recorder now covers 14 births, 12 prebirth searches and one cross-team reroute; native success/abort cache-lifetime checks remain pending.

- Begin the isolated main integration with the frozen AIR frontier, preserving its runtime and approved ABI 2 interface. Combined verification is pending.

- Applied the published 40-minute CI job limit from PR #192 to AIR PR #188. Its prior run `38442565009` passed formatting and strict Clippy on all platforms before all three jobs exceeded 20 minutes during workspace tests; no assertion failure appears in the preserved logs. Remaining tests and release builds still require fresh completion. Runtime, gates and approved ABI 2 remain unchanged.

- Refreshed AIR PR #188 onto the landed server-provider main `a173dc7`, retaining unchanged AIR/core/tick code and canonical server provider bytes. Both additive documentation histories are preserved; fresh combined checks are required.

- Refreshed the published AIR and ordinary-tick frontier in PR #188 onto main `13a8d1f`, preserving checked aircraft, support, carrier and Default caller code. Retained both additive changelog histories and the approved ABI 2 header. No future ordered-event or construction code was imported; fresh platform checks cover the combined head.

- Verified the ordinary AIR/support caller on Mac arm64 at db3da8d: 56 final focused simulation debug tests, all 267 release workspace tests, strict Clippy, formatting and release FFI pass. The unchanged core's 57 debug passes remain attributed to 2d3b860. Independent hashed copies pass 38 debug and 38 release tests. Recorded both actual test dependency repairs and preserved their failing logs; the full-source AIR replay covers 10 traces and 4,972 steps. Logistics, unsupported aircraft weapons, later construction/event output, hosted platform checks and full room startup remain separate.

- Restored the verified coherent support recorder and fixture together after the AIR union retained an older ground-only fixture schema. The actual AIR runner's three debug tests now pass, but all eight support tests failed in setup because their restored factory requires the coherent `units` array. This repair copies the checked provider's original files exactly; runtime, guards, RNG and the separate ground full-step fixture are unchanged. The failed log and 35 preceding debug passes are retained; final combined proof remains pending.

- Corrected the AIR replay's seed readback to the JavaScript signed 32-bit representation, found at its first full-step comparison. Native and source seeds already had identical bits; runtime random state, authored setup and fixtures are unchanged. Removed seven unused aviation-test imports reported by the same build. The candidate passed 57 core debug tests and 18 earlier simtest checks before this failure, with two AIR admission checks also passing; combined final proof remains pending.

- Restored the verified Unseen and Population support denial mappings lost during the aircraft caller union, found by its first native compile. The existing public denial meanings and all command siblings remain unchanged. No tests ran before this compile failure; repaired combined verification is pending and the failure log is preserved.

- Normally incorporated the verified coherent support provider successor into the separate aircraft caller. Runtime support remains identical to the reviewed 817b96d body; its actual test-only compiler/numeric repairs and evidence are retained. Shared caller metadata guards and new scheduling remain separate, with combined native verification pending.

- Preserved complete support cooldown-key and player/cover team admission while attaching general AIR support. Independent review found that dropping the old ground metadata bindings could consume queued input before a missing cooldown failed. Both the legacy ground helper and new caller use one read-only metadata guard; whole-boundary malformed-key/team regressions retain clock, keys, wallets, state and timers. Native assembly checks remain pending.

- Connected source-reviewed aircraft turns and canonical off-map support to the single ordinary tick caller in a separate source assembly. Aircraft continue before ground timers/work/riding; late captured strikes run before one Aviation AA pass and one cover/cooldown decay. Queue-boundary and post-command state guards remain distinct. Replaced the old bombing-refusal test with actual queue/payment/timer assertions because that capability is now attached; combined native proof is pending.

- Normally incorporated the checked carrier closure into the separate aircraft source union, preserving the accepted Board route endpoint repair and all proof evidence. Rust aircraft/support providers remain their reviewed bodies; real AIR scheduling and combined native checks remain pending.

- Normally merged the source-reviewed coherent support provider into the separate aircraft dependency union. All off-map strikes now use canonical Game.strikes and its timing metadata; migrated existing ground/FPS projections and retained the ground-only guard/default assertions without changing original fixtures. AIR scheduling and coherent native proof remain pending, and frozen carrier/native branches are unchanged.

- Normally joined the source-reviewed aircraft runner provider into a separate carrier descendant, preserving Board/Unload, Entrench and aircraft command variants. Aircraft birth/retirement metadata and post-command validation remain canonical. The caller still refuses AIR until the support authority migration and real phase hookup; this uncompiled source composition changes no frozen native candidate.
- Verified the ordinary carrier tick assembly on the Mac (arm64) at 49734cc: 80 focused debug tests, all 246 release workspace tests, strict Clippy, formatting and release FFI pass. Independent hashed copies pass 19 debug and 19 release tests. The unchanged full-source capture covers 11 cases, 22 commands, 20 steps and 57 snapshots; the real caller replays both arrival orders through 40 advances, 44 receipts and 62 state checks. Recorded the actual Board routeEnd repair and preserved its first failing log; AIR, thrown ejection, broader transport effects and full match start remain separate.

- Fixed the Board command dropping its pathfinder route endpoint, found by the first actual carrier native replay. Accepted boarding now publishes the same canonical routeEnd that original findPath records, after route and paid-work cancellation preflight; the original full-step fixture and actuator resets are unchanged. The initial candidate passed 49 core debug tests and 14 earlier simtest checks before this differential failure; final repaired verification remains pending.
- Carried the reviewed local observation-index repairs into all ordinary recipient refresh, point visibility and wreck reads. These queries preserve maintained gameplay bucket order; staged-observer integration and its native regression checks follow separately.

- Normal-merged the final source-reviewed carrier admission repair into the actual-runner consumer. Idle ground actor checks now precede clock and input changes; original source captures and consumer bodies remain unchanged. Combined native proof is pending.

- Corrected the full-step carrier consumer’s absent-pace check after reading the actual native factory: source absence maps to the canonical NaN sentinel, while received numeric pace still compares exactly. No runtime or original fixture changed; native execution is pending.

- Added a native actual-runner consumer for all 11 original full-step carrier cases. Both recorded arrival permutations enqueue 44 commands through 40 real tick calls and compare 62 initial/post-step projections. The source omitted mode stays native Default; no seed reset or expected-state injection is used. Source checks and formatting pass; native execution remains pending.

- Normal-merged the source-reviewed carrier tick owner and checked Default runner into the full-step oracle tree. Existing queue variants and provider bodies are preserved; the new carrier composition awaits native replay.

- Recorded unchanged full source carrier steps: 11 cases, 22 commands, 20 steps and 57 snapshots. Passive grid observations and genuine failed/deferred routes replace observation rebuilds and post-command setup primes. Native actual-runner replay awaits the sole tick owner's transport hooks; no broader transport claim is made.
- Matched carrier pre-clock admission to the actual early actuator for idle ordinary ground actors. Independent review confirmed finite negative suppression could otherwise fail only after clock/input mutation. The regression now preserves queued boundaries, all unit fields and timers for that case; idle operative and skipped building turns retain their source gates. Native composition remains pending.

- Fixed a carrier tick admission shortcut found by independent review: a nonriding Game unit with a retained carrier relation now reaches canonical parity validation before commands, clock or timers mutate. The whole-admission regression preserves both queued boundaries and all canonical timers on refusal. Native execution remains pending.

- Normal-merged the checked ordinary Default runner into the separate carrier integration, preserving the new riding/boarding sites and canonical command siblings. The 240-test predecessor proof remains distinct from the uncompiled carrier composition; no frozen proof branch changed.

- Added source-written carrier tick admission and actual early riding/late boarding sites in a separate integration tree. Canonical pose/grid and ability cooldown update before the rider continues; OnFoot prunes stale cargo and Boarded skips the remaining turn. Existing validators preflight active reciprocal relations and queued Board goals, retaining missing/dead target clearing while refusing thrown ejection and boat/rail/garrison transport. Native composition remains pending.

- Joined the checked combined tick runner and recorded ground carrier provider in a separate full-step oracle/consumer tree. Both Entrench and Board/Unload remain in the single command queue; existing phase bodies are retained. Carrier tick hooks, the new source capture and combined native proof remain pending.

- Verified recorded ground carrier commands on Vostro at 45e0607: 12 focused debug tests, all 211 release workspace tests, strict Clippy, formatting and release FFI pass. Merged the published carrier evidence ancestry using documentation-only changes; Rust and harness files remain identical to the compiled head. Full tick attachment and three-platform CI remain separate.

- Repaired the recorded-carrier guard test's private command-field access found by the first native compile. A test-only read accessor preserves the path-tick snapshot without changing runtime field visibility or source behavior. No native tests ran before this compiler error; verification is restarting at the repaired head.

- Merged the published engineering evidence ancestry into the verified carrier stack. Rust sources, test fixtures and harnesses are unchanged from the Vostro-tested carrier checkpoint.

- Verified the coherent ground-carrier component on Vostro at 8ef9c7e: nine focused debug tests, all 208 release workspace tests, strict Clippy, formatting and the release FFI build pass. The 14-trace, 66-action original-source oracle is unchanged. Recorded Board/Unload dispatch and tick attachment remain separate.

- Merged the checked engineering dependency into a separate carrier source successor, preserving the carrier component and its 14-trace, 66-action oracle. Carrier native and recorded-command consumer checks remain pending; the frozen original checkpoint is unchanged.

- Added an actual-source full-carrier refusal with a paid Dig still active, followed by unload and successful boarding. The replay now requires refusal to preserve the job and spent wallet before successful admission cancels it without refund. Native proof is pending.

- Fixed deferred Board error handling found by independent review: queued callback facts now validate before recipient observation or scheduler mutation. A late malformed or unsupported carrier leaves both queued requests, represented memory/Fog, unit paths and retry/budget state intact on refusal. Native verification is pending.

- Connected Board and Unload to the existing recorded command parser and dispatcher, and attached live carrier goals to the shared path scheduler. The pinned-source fixture now has 19 traces and 97 actions, including immediate searches, moved deferred goals, retry drops and paid-work refusal. Native replay and full tick attachment remain pending.

- Joined the source-reviewed carrier component to corrected engineering input ancestry in a separate recorded-carrier tree. Existing command variants and canonical metadata remain intact; parser, scheduler and native proof follow on this isolated branch.


- Added a bounded ordinary Match carrier component using canonical board/cargo/riding state, own-seat reservations, recipient-aware routes, paid Dig cancellation, physical ground boarding, riding pose updates and manual unload. The pinned-source recorder covers 14 traces and 66 actions, including stable selection ties, a hidden obstacle and carrier/grid flag receipts. Boats, rail, garrison exits, unrepresented building/entrench work and wrecked-carrier ejection remain explicit unsupported boundaries; command parser/scheduler attachment and native verification are pending.
- Independently replayed the Default proof's copied core, support and mass-project binaries in both profiles: all 80 test executions pass, with seven artifact hashes, 13 compiled-source hashes and 13 gate-log hashes verified. This documentation closure changes no Rust or harness file.

- Verified the ordinary Default caller and provider assembly on the Mac at `07250fdf`: all 240 locked workspace release tests, 40 distinct focused debug tests, strict all-target Clippy, formatting and the release FFI build pass without source repairs. All 13 original support traces now run unchanged through 2,705 ticks and 153 checkpoints, including Default's 45 ticks and nine checkpoints; the seven mass-project cases also pass. Raw empty-string feature defaults, unsupported modes, AIR/logistics scope and hosted or Unreal acceptance remain separate.
- Normally merge main `a173dc7`, including the landed server snapshot/timing frontier, into the 40-minute snapshot CI candidate. Server files merge without source conflicts; core and engineering consumers remain unchanged. Retain both documentation histories and require the fresh combined platform matrix.

- Adopt the central 40-minute CI budget in the snapshot frontier after all three first-run jobs reached the 20-minute limit during World memory replay. Each completed 272 test executions with no failed or ignored tests before cancellation. Every original check and test remains enabled; the fresh combined run is pending.

- Refresh the consolidated server and recipient-snapshot frontier onto main `13a8d1f`, retaining the verified engineering and selected-delivery consumers and the approved ABI 2 interface. Only changelog history required conflict resolution; fresh combined platform checks remain pending.

- Verify engineering snapshots and scuttling at compiled `09d79ab` on Mac arm64: 26 focused debug tests, all 272 locked release workspace tests, strict Clippy, formatting and release FFI pass. Independent hash-checked copies pass 52 debug/release executions. The replay covers five original cases, 481 full ticks and 513 states with focused works, worker rows/plans/orders, paid bindings and wallets. Full snapshots, transport and other platforms remain separate. Normally merge the published selected-delivery evidence without changing tested Rust or harness files.

- Verified selected recipient delivery and its canonical prerequisite union on Vostro Linux x86_64 at compiled `70f420a`: five changed consumer debug tests, all 270 locked/offline release workspace tests, strict all-target Clippy, formatting and release FFI pass. All four selected-seat and inherited admission regressions execute in release. Three current-source core compilations and the separate Clippy check confirm source provenance. Earlier runtime-identical checks passed 34 focused debug tests at `8f32198` and one support consumer at `0420c51`. This evidence delivery preserves all tested code and fixtures; server transport and broader actor/mode integration remain separate.

- Correct the scuttling atomicity regression to use the recorded startup scene with two live owned units. The first engineering native check passed the orphan-membership guard, then found that the original selected scene contained only one owned unit before the actuator ran. Runtime and Source fixtures are unchanged; fresh combined gates remain pending.

- Converge the engineering replay with the three reviewed timeline test adapters. Preserve both parents' runtime, recorded Source fixtures and strict comparisons; fresh verification of this combined head is pending.

- Adapted the two remaining obsolete timeline test serializers after full release compilation found the mass-project helper still reading struct fields. A repository-wide audit also found the same access in the companion-tick helper. Both now serialize actual Conquest samples and explicitly refuse Territories. Runtime, fixtures and strict assertions are unchanged. The changed ground-support debug consumer passed at `0420c51`; no release tests ran there. Original checks reproduce seven mass-project cases (193 steps, 215 snapshots) and fifteen companion traces (506 steps). Fresh combined gates remain pending.

- Adapted the inherited ground-support test helper to the canonical timeline enum. Actual Conquest samples retain the original `{t, vp}` shape; Territories samples explicitly refuse in this Default/Conquest recorder. Runtime and Source fixtures are unchanged. The fresh `8f32198` check passed all 34 focused debug tests, then full release compilation found the obsolete struct-field accesses before any release tests ran. The unchanged original recorder reproduces 13 traces, 2,705 ticks and 153 checkpoints. Fresh release and strict gates remain pending.

- Add the complete original engineering snapshot replay to the selected-delivery/scuttle union: five cases, 481 actual ticks and 513 states. Runtime and frozen Source consumer bodies are retained; the coherent native cycle is pending.

- Converge real selected-recipient delivery with engineering projections and recorded scuttling. Preserve the exact shared compile fixes and original Source works-field fixture extension; this combined native proof is pending.

- Normally merged the source-reviewed Destroy actuator and closed both engineering replay tails. The consumer now retains all five unchanged source cases, 513 snapshots and 481 full steps, including dead-worker omission and actual retirement. Combined native verification remains pending.

- Require the engineering replay runner to return no outside environment effects before passing an empty effect batch to the snapshot collector. This protects the focused quiet scene boundary; native execution is pending.

- Normally merged the independently source-reviewed engineering snapshot collector into the separate replay consumer. Existing recorder and consumer bodies are unchanged; the combined native gate and scoped Destroy continuation remain pending.

- Corrected the engineering replay draft to retain the original snapshotFor fog reads. Its focused payload comparison still covers engineering rows; no native proof is claimed.

- Added a source-written engineering snapshot consumer using canonical staged actors, actual command admission, the single tick runner and recipient collectors. It covers 509 recorded states and 479 full ticks, preserves actual Default options and leaves the two unrepresented Destroy witnesses source-only. Native verification awaits the collector dependency and CI lease.

- Added an original-source engineering snapshot recorder with five cases, 481 full ticks and 1,539 recipient results. It records mixed project segment kinds, allied paid work, queued join anchors after project deletion, unrounded work coordinates, progress tails and dead-worker omission after an actual destroy command. Native replay remains pending.
- Add recorded Source scuttling through the canonical command path. Owned live non-riding selections get zero HP and an own-owner last hit, while work, controls and wallets stay unchanged until the next retirement phase. Preflight the complete selection before writes; add an atomic missing-metadata regression.

- Extended the original snapshot recorder's partial-field boundary to include the newly represented canonical `works` field. Fresh `244931d` native checks compiled and passed all four selected-delivery tests, then two older exact-key tests rejected that added field. Regenerated 219 partial results from unchanged pinned Source; every prior fixture byte remains identical after removing only the new recorded fields. Runtime and strict equality assertions are unchanged; fresh combined native proof remains pending.

- Fixed two inherited compile errors found by the fresh selected-delivery Vostro check at `4071c71`, before any tests ran. Snapshot admission now uses the canonical listed-project getter without exposing private state; the recovery fixture keeps one `actor_order: None`. Removed an unused snapshot test import. Source reanchor and a fresh combined native cycle remain pending.

- Normally merged the canonical engineering and common actor-admission prerequisite into selected delivery. Shared actor checks no longer project skipped private wallets; selected preflight owns those recipient-local checks. Preserved both parents' source fixtures and admission regressions. Combined source review and native proof remain pending.

- Added a selected-delivery regression for a skipped malformed private wallet. Global cache admission accepts the represented actor frame; only a selected recipient's private projection may reject it. The existing all-seat API still validates every private recipient. The shared actor helper now preserves that boundary; combined native proof remains pending.

- Added ordered selected-seat snapshot delivery. Empty selection bypasses caches and collectors; invalid or duplicate seats refuse before publication. Only selected seats collect terrain, fog and remembered lists, while skipped seats retain pending cells, outboxes, fog acknowledgments and wreck memory. The original room callback and full/omitted-mask collectors reproduce 11 actions with 16 recipient results. Native verification remains pending.

- Verified the normally merged quiet and active recipient snapshot consumers on Vostro Linux x86_64 at compiled `1ab2314`: 29 focused debug tests, all 215 locked/offline release workspace tests, strict Clippy, formatting and release FFI pass. Both the deferred receipt-action regression and quiet/active whole-admission guards pass. This evidence update preserves all tested Rust and harness files; transport and unsupported actor/mode projections remain separate.

- Keep common snapshot actor admission independent of unselected private wallets. Delivery preflight still validates every selected recipient before writes. Add an orphan project-membership regression proving no terrain, fog, list or receipt owner changes on refusal.

- Add real paid and shared engineering work to ordinary recipient snapshots: allied unrounded work rows, activity flags, digging progress, current plans and queued project anchors. Validate all canonical project/member/job bindings before delivery. Preserve quiet-frame refusal of active work; original Source replay and combined native verification are pending.
- Admit the actual typed Default alias in ordinary snapshots without rewriting mode state. Genuine mode objects remain refused. The invalid bare Dig flag test now checks canonical activity refusal.

- Combine the actual Default tick and typed snapshot prerequisites for active engineering recipient views. Preserve the single startup initialization, staged observer receipt and canonical unit/job owners; the combined native proof is pending.

- Normal-merged the sole tick owner's immutable Default guard and reviewed provider aliases into the separate actual-source consumer. The checked support/project ancestry and all provider bodies are preserved; combined native checks are pending.

- Consume all 13 unchanged original-source ground-support traces through the actual typed mode, including the 45-step Default case. The complete consumer checks 2,705 ticks and 153 recorded checkpoints; the obsolete Default-refusal test is removed. Provider and sole caller aliases are integrated separately; this new combined native proof is pending.

- Admitted the ordinary Default alias in the sole tick guard after the real called providers were audited and their reviewed guard aliases were normally merged. Game.mode must remain absent; existing options, raw source configuration, RNG and order sequencing are unchanged. The actual Default replay and first composed native proof remain pending.

- Normal-merged the reviewed ordinary Default provider aliases into a separate successor of the verified support/project closure. Existing Source configuration and canonical state remain unchanged; the sole caller guard and actual Default replay are separate source changes with native proof pending.
- Split aircraft queued-boundary admission from post-command current-state admission. The tick owner correctly identified that dispatch advances the queue while Game still has the old clock, so reusing the queued-boundary check would reject accepted ticks. A focused consumer dispatches a real aircraft Move and checks the separate pure state validator without advancing the clock or mutating canonical state. Native verification remains pending.

- Corrected the guard consumer's pending-count query to use its actual MatchCommands owner. Independent source review identified this method-owner mistake before any native build; the canonical queue remains private.

- Source review caught a private command-queue access in the new aircraft guard consumer. It now uses the existing public pending-count and command-boundary checks with a real queued order, preserving command-owner privacy. The automatic-weapon refusal scene now carries an active patrol mission so it reaches the actual unsupported Source phase instead of legitimately returning home. Native checks remain unrun.

- Added a pure complete-current aircraft runner boundary hook, rejecting orphan sortie/AA identities before queue or clock mutation. Shared canonical aircraft scene helpers now serve both component and actual-runner consumers. The new recorder retains ten unchanged Source full-step traces (4,972 steps, 9,965 observed AIR/AA calls); the new native consumer calls only advance_tick and compares every step without copying phase outputs into Match. The sole caller still awaits its owner's scheduling change, and native checks remain unrun.

- Normal-merged the verified aircraft provider into a separate checked SupportMass caller descendant without changing its scheduler. Preserved newer command siblings, field-work retirement sidecars and captured-burn fixtures, retaining all 51 environment cases (270 actions). Aircraft births now stage canonical Ability and Recovery defaults and refuse occupied sidecar IDs. Ground support remains its existing authority pending the support owner's migration; actual aircraft runner consumption and native proof remain pending.

- Corrected the inherited ground-support scope note to acknowledge the mass-project phase in this coherent head. Rust and harness trees remain identical to tested 0f7850d.

- Verified the combined ground-support and mass-project tick assembly on the Mac (arm64): all 239 workspace release tests, 78 affected debug tests at the same runtime, strict Clippy, formatting and release FFI pass. Independent hash-checked copies pass 28 debug/release tests. Actual runner replay covers 12 Conquest support traces (2,660 ticks, 144 checkpoints), real Default refusal and seven project cases (193 ticks, 215 snapshots). Recorded two consumer-only compile repairs; Default alias, carriers, aircraft and full match start remain separate.

- Raised the ground-support test crate's macro expansion limit for its complete canonical unit projection after the first native compiler reached serde_json's default recursion ceiling. All observed fields and runtime behavior remain unchanged; native checks continue at the repaired source.

- Corrected the mass full-tick consumer to read path-request statistics through the existing command owner. The first composed Mac run passed all 42 affected core debug tests, then stopped on the missing Match-level accessor before simtest execution. Runtime, scheduler, RNG and original fixtures are unchanged; final native gates are restarting.

- Normal-merged both independently reviewed actual-runner consumers into the support/project composition: 12 Conquest support traces plus real Default refusal, and seven mass-project cases through 193 real ticks. Original fixtures remain unchanged. Combined native compilation and replay are pending.

- Normal-merged the verified reaction closure into the support/project continuation. The 64 debug and 227 release Vostro results belong to that frozen predecessor; this broader caller still awaits native proof. No Rust or harness file changed in this evidence merge.

- Wrote a native mass-project replay consumer for the frozen original-source full-step fixture: seven cases, 193 real runner steps and 215 checkpoints. It preserves startup actors, canonical project and paid-work identities, payments and income, queued joins, death cleanup, Stop, completion and route-drop facts. It uses the sole runner and fresh-scene clock/path configuration, preserving native random streams. Formatting and source-fixture checks pass; native execution remains pending.

- Normal-merged the mass-project admission helper's checked documentation handoff. Its four debug guards and 214 release workspace tests establish the helper, not the new full tick composition; caller/runtime and recorder files are unchanged by this evidence merge.

- Added a source-written whole-scene admission test for configured tick 18 and the next real runner boundary. It checks empty-queue restoration, unchanged RNG/wallet, running/primed/pending-input refusal and invalid-clock atomicity; native execution is pending.

- Added deterministic initial tick path configuration with the unchanged 4,096/20 defaults. Trusted fresh scenes stage an empty command-queue restore and clock together before any writes; pending, running or faulted queues cannot be rewound. The actual mass retry-one source scene can now use the sole scheduler without manual phase calls. Combined native proof remains pending.
- Extend the separately reviewed ordinary Default alias to typed Dig admission, requiring absent Game mode and preserving real job, wallet and terrain-read checks. The new regression replays an actual source paid Dig command against both canonical aliases and protects existing paid work on refused mode contexts. Native execution remains pending.

- Accept the existing ordinary Default alias in canonical ability, recovery and shared-project guards when Game has no mode object. Three original-source mode cases execute three accepted commands and six full steps, including capture, income and VP victory; omitted mode and explicit Conquest match. Literal empty-string mode retains its distinct optional Tech and Logistics boundary. A real paid-job provider admission test is written; native and combined caller checks remain pending.

- Connected canonical mass-project admission, early recount and per-unit segment allocation immediately before paid field work in the separate continuation. Retirement and accepted retreat now validate both paid-job and project-membership parity before sole cancellation. Construction remains excluded; native full-step comparison is being written and no combined proof is claimed.

- Normal-merged the corrected source mass-project tick provider into a separate ground-support descendant, preserving the newer ability admission regression and actual operative/reaction caller. Canonical jobs and memberships remain singular; combined native proof is pending.

- Fixed the source-visible Default-refusal comparison for the fresh unit's absent-pace NaN sentinel. A detached unit snapshot uses finite comparison values while checking original pace bits separately; live Match state is unchanged. The ground-support consumer explicitly restores recorded environment-seed and wind setup facts for its differential scenes, and makes no raw constructor-seed claim. Native verification remains pending.

- Added a source-written full-step ground-support replay consumer for the actual composed Match runner. It compares 12 Conquest traces, 2,660 ticks and 144 checkpoints, protects source-silent health, pose, identity, story and random state plus captured unit membership, and verifies canonical timers/effects/terrain/story/IDs and OffMap draw state. The Source Default case remains an explicit read-only runner refusal; its lower-level support component evidence is retained. A read-only source observation audit confirms 5,104 quiet-tick health/pose/ID/story/OffMap-state checks across sampled and unsampled original runs. Fixtures, the sole caller and Match RNG are unchanged. Native verification remains pending.
- Normal-merged the reviewed test-only reaction observation repairs into the separate ground-support continuation, preserving the actual support caller and aircraft refusal regression. Combined native proof remains pending.

- Defined the old-clock command boundary once in the new ground-support caller, reusing it for dispatch and post-command validation. Source review caught the missing local variable before any native build.

- Connected ground support admission and late strikes to the separate ordinary tick continuation. The actual captured actor list feeds strikes after projectiles; the canonical phase then decays covers and cooldowns once before living weather. Updated the earlier whole-admission regression to refuse aircraft support, while ordinary ground support is now represented. Combined native replay remains pending.

- Normal-merged the reviewed ground-support tick provider into a separate continuation of frozen reaction source c22969b. Preserved its canonical strike, event and cooldown ownership; actual caller wiring and combined native proof remain pending.
- Removed the stale source-only label from the verified reaction parity note. Only documentation changed from tested e14cde9.

- Verified the ordinary reaction tick assembly on Vostro (Linux x86_64): 64 affected debug tests, all 227 workspace release tests, strict Clippy, formatting and release FFI pass at e14cde9. Independent source review and 19 original-step traces (2,474 ticks, 354 checkpoints) pass, including paid-work cancellation and repaired retreat completion. Ground support and mass-project descendants retain separate pending native proof; server match start remains refused.

- Normal-merged the operative documentation closure into reaction evidence. No Rust, harness or fixture changed from tested reaction head e14cde9.

- Repaired two reaction consumer checks exposed by the first Vostro debug run: observe the lazy Combat stream through a test-only clone before the first real draw, and compare the absent pace NaN sentinel by bits before whole-unit equality. Runtime, fixtures and live RNG remain unchanged; full native gates are pending.

- Updated the inherited operative design note to reflect its completed coherent Mac proof. Reaction composition still awaits its own native cycle.

- Fixed accepted ground retreat to commit its real route endpoint to canonical control state. A preceding Move previously left a stale endpoint, preventing home arrival from clearing retreat state. The added actual-source Move-to-retreat trace completes at home on tick 53; the full recorder now has 19 traces, 2,474 ticks and 354 checkpoints. Combined native proof remains pending.

- Added source-written full-tick reaction replay and whole-admission regression coverage. The separate runner now refuses enabled logistics, canonical convoy state and nonordinary internal mode state before queue or clock mutation while those phases remain disconnected. Native compilation and execution remain pending.

- Documented the separate ordinary reaction tick source composition, actual source fixtures and retained unsupported boundaries. Combined native replay remains pending.

- Normal-merged the verified operative runtime, fixture repairs and documentation into the separate reaction source assembly. Preserved the new reaction sites and original added traces; native proof of this reaction composition remains pending.

- Added source-written ordinary reaction tick sites: timer decay, automatic retreat before autocast and reaction before movement. Factored the existing pure retreat predicate for pre-clock unsupported exit admission and consumed the canonical paid-work cancellation provider. Seven new actual-source cases expand the recorder to 18 traces, 2,274 ticks and 154 checkpoints; combined native proof remains pending.

- Accepted ground retreat now cancels the canonical paid field-work descriptor after route preflight, without refund; refused routes retain the job. Construction and unrepresented mass projects remain explicit refusals.
- Updated the inherited operative design note to reflect its completed coherent Mac proof, preserving the pending platform and transport boundaries. Rust and harness trees are unchanged.

- Normal-merged the checked engineering evidence into the operative closure. Only documentation changed from compiled head 3a40f7b; all Rust and harness trees remain identical.

- Verified the coherent Conquest engineering, ability/recovery and operative tick assembly on the Mac: all 225 workspace release tests, 73 affected debug tests at the same runtime, strict Clippy, formatting and release FFI pass. Independent hash-checked debug/release binaries pass 42 tests. Original replays cover 2,185 ordinary ticks and 506 operative ticks. Recorded the retained operative owner cleanup and concrete fixture/oracle repairs; ordinary reactions, supply orchestration, operative geometry/settlement interoperability and full match start remain separate.

- Restored the routing fixture's `Smoke.remaining: None` initializer after equivalent parent fixes merged without that required field. Both checked parents retain the same vision-only lifetime value. The coherent proof passed all 73 focused debug tests before the release compiler exposed this fixture-only omission; runtime and original recorder outputs are unchanged.

- Released retained operative control, firing and path-request state at the existing no-flight Combat cleanup boundary. The first full operative replay reached tick three after death and found stranded owner rows whose Combat backing had been collected. All shooter metadata remains while any canonical flight references it; strict orphan admission, the recorded queue and allocator remain unchanged. The death-delay regression now covers collection and continued ticks, with complete gates pending.

- Fixed the full-step Dig recorder to copy remaining cell tuples at each checkpoint. The live source deque later emptied earlier saved arrays, falsely recording zero cells at tick one. Regeneration now retains four, three, two and one cells before completion; all ten other traces and the ordering case remain unchanged. Runtime work, payment and timing are unchanged, and native gates are restarting against the corrected oracle.

- Aligned the tick consumer's optional control projection with the original recorder's observed fields. Ability and Dig cases enqueue commands but do not record control rows; the first native run added those extra rows and failed an otherwise exact tick-one comparison. Dedicated command traces still compare every recorded control row. Runtime scheduling and original fixtures are unchanged; full gates are restarting.

- Fixed the ordered-retirement regression's snapshot setup to supply every live unit's canonical firing timer. The first composed native run passed 30 library and two field-work tests, then the new regression panicked on its empty timer map before exercising retirement. Runtime retirement and source fixtures are unchanged; complete gates are restarting at the corrected checkpoint.
- Added source-written ground-support tick preparation over the checked component. Read-only boundary checks preserve ordinary admission denials and refuse unsupported aircraft/coarse strike contexts before clock changes. The late helper preserves captured membership and strike-before-timer ordering; Default and Conquest share only the absent-mode ordinary context. The unchanged full-step recorder reproduces 13 traces, 2,705 ticks and 153 checkpoints, including raw timers/effects and source draw accounting. Native preflight regressions await separate tick composition and native proof.

- Integrated the checked ground-support component into a separate source-only tick-provider tree. Frozen tick behavior remains unchanged; the future support phase caller and native composition checks remain pending.

- Normally converged the verified quiet snapshot and active-list providers, retaining their original fixtures, rollback tests, staged observation and canonical list guards. Both now use one immutable terrain preparation without a component preview copy. Actual collection preserves deferred registration, acknowledgment and source-frame capture; a focused regression distinguishes empty registration from an unchanged-key no-op. World birth metadata identity checks remain intact. This combined source needs its own review and native proof.

- Merged the published quiet-snapshot evidence into the verified active-list delivery, preserving every tested Rust and harness file. The draft now has a real quiet-provider ancestor; broader staged-observation and World-memory prerequisites remain explicit, and convergence with the newer root stack is separate.

- Verified canonical recipient lists and bounded ordinary active-list snapshots on the Mac at compiled 48c7e15: 12 affected snapshot debug tests, all 213 release workspace tests, strict Clippy, formatting and release FFI pass. Runtime-identical 4140ae0 also passed 25 focused debug tests. Source evidence covers five list traces and 92 actions, 11 active frames and 33 full recipient results, alongside the existing quiet and delivery fixtures. World full envelopes, active actors and transport remain separate.

- Rewrote the active-list rejection regression's indexed wreck loop as an enumerated iterator after strict Clippy flagged it. Assertions and runtime behavior are unchanged; the first combined candidate passed all 25 focused debug and 213 release workspace tests before that lint failure.

- Adapted the convoy routing consumer to the recipient observation context and sole Environment metadata owner, preserving its immediate receipt commit. Static list/snapshot readiness review found the old helper signature still in that caller; convoy behavior and source fixtures are unchanged. Combined native verification remains pending.

- Extended the bounded Conquest seat snapshot with canonical remembered wrecks and discovered mines. The original-source fixture adds 11 frames and 33 complete recipient results covering visibility, removal, rediscovery, moving debris and discovery order. Every seat's actor, terrain and list producer admits before remembered state or delivery changes; regressions cover a later seat's missing wreck metadata and invalid terrain. Adapted the recovery mine writer to the sole ordered discovery owner. Combined native verification remains pending.

- Integrated the coordinated source-only ordinary list batch preparation API into active snapshot prerequisites. All-seat list replacements remain unpublished until producer/source/prior-memory checks finish; independent review and native verification remain pending for this union.

- Preserved the independently reviewed, Vostro-verified quiet snapshot constructor, actor-order and ordinary logistics startup repairs in the separate active-list extension. The active-list dependency union still needs its own native proof.

- Integrated the source-cleared canonical recipient list and staged observation prerequisites into a separate active-list snapshot extension. Preserved the ordinary snapshot guard and existing actor exclusions. Native verification and all-seat list preparation remain pending.
- Verified the quiet snapshot admission repair at `01779f6` on Vostro Linux x86_64: 16 focused debug tests, all 206 locked release workspace tests, strict Clippy, formatting and release FFI pass. Normally merged the published prerequisite evidence from PR #159; this delivery changes documentation only over the tested repair.

- Fixed quiet snapshot admission so malformed lazy terrain in a later seat cannot publish an earlier seat's memory or pending acknowledgment. Actual refresh and read-only preflight share one preparation function; no Match, World or memory component is cloned. The whole-admission regression covers remembered rows, outboxes, routes, World pending state, fog and delivery flags. Independent source review and native checks pass at `01779f6`.

- Normally merged the frozen quiet snapshot feature into the reviewed canonical prerequisite union. Kept current World memory and startup metadata while preserving the quiet admission and its original fixtures. Source checks pass for 73 states, 219 partial and 219 full snapshots, 13 delivery steps with 39 recipient reads, and four World memory traces with 120 actions. This merge passes 23 focused debug tests, all 205 release workspace tests and strict gates at `28712a2`; the later admission repair has its own proof.

- Verified the actual snapshot prerequisite merge at runtime/test head `26113c5` on Vostro Linux x86_64: 28 affected debug checks, all 203 locked release workspace tests, strict all-target workspace Clippy, formatting and release FFI pass. The final evidence update changes documentation only. Quiet composition has separate verification.

- Joined the actual pre-quiet snapshot prerequisites with the current ability and recovery provider through a normal merge. Kept shared Assault startup, ground support and recipient projections, and canonical World metadata. Added only the required World support default, ordinary post-routing logistics initialization and full-current recovery fixture context. Original-source checks match 72 cached states, 216 recipient projections, 13 delivery steps, 39 recipients, four World traces with 120 actions, and 60 ground support traces with 1,400 checkpoints. Independent source review and combined native checks pass at `26113c5`. The prerequisite itself excludes quiet composition.

- Verified the repaired quiet Conquest snapshot assembly on Vostro Linux x86_64 at `5efaf17`: 21 focused debug tests, all 201 locked release workspace tests, strict Clippy, formatting and release FFI pass. Original-source checks cover 73 states, 219 partial and 219 full snapshots, plus 13 delivery steps and 39 recipient reads. Active actor/list integration and server transport remain separate.

- Restored the ordinary Conquest logistics initialization call after the shared startup refactor. The native supply regressions exposed empty reserves and an absent convoy service. Initialization again runs after bases, metadata and recipient routing; disabled logistics and other modes keep their existing limits. Combined native verification is pending.

- Fixed two snapshot dependency compilation omissions: initialized the seven canonical World Match owners and supplied the recovery fixture's full-current actor-order argument. Restored the World-only refusal for unrepresented logistics startup. Existing publication callbacks and snapshot mode limits are preserved. Combined native verification is pending.

- Added a quiet snapshot admission regression for an invalid remembered-mine cell. The existing shared routing guard rejects it before terrain or fog acknowledgments change; no runtime behavior changed.

- Added an internal complete seat snapshot for explicitly admitted quiet ordinary Conquest frames. Before terrain/fog delivery, it checks actual persistent actors, paid work, recipient remembered wrecks/discovered mines and caller-owned environment events; unsupported state refuses instead of receiving empty defaults. The original recorder now checks 73 states, 219 partial projections and 219 full source snapshots, including technology omission. Combined native verification is pending; transport, spectators and active actor/list projection remain separate.

- Preserved the final verified movement snapshot repair and evidence in the separate composition dependency union. The composition descendant still needs its own combined native checks.

- Integrated the verified FieldWorks and ability/recovery provider into snapshot composition prerequisites. Preserved shared startup publication, support command dispatch and canonical movement-result tails while adding the owner's ability dispatch and cancellation component. Combined native verification remains pending.

- Added canonical ground support strikes and team fighter cover to the internal Conquest recipient cache, validated shared finish fields, and kept Assault and World snapshots refused. The original cached-source recorder now checks 72 states and 216 recipient projections, including real support command admission and mixed actor rounding. Combined native validation is pending; complete seat envelopes, active flights/shots and remaining list/work providers stay explicit boundaries.

- Integrated verified ground support and shared finish prerequisites into the separate snapshot composition branch. Preserved ability, recovery and firing initialization at the prepared publication callbacks after the shared startup refactor, keeping one publication authority. The combined branch still needs native validation; this does not enable another snapshot mode.

- Recorded the exact verified snapshot runtime head and immutable archive hash in DESIGN, replacing pending native status for the completed represented fields. Tested Rust and harness files remain unchanged.

- Verified the internal recipient snapshot and canonical movement checkpoint on Vostro Linux x86_64 at 91737e3: nine focused debug tests, all 164 release workspace tests, strict workspace/all-target Clippy, formatting and release FFI pass after clean package builds. Original source fixtures cover 70 states/210 cached projections, 13 delivery steps/39 reads and 58 command traces/259 steps. Full message envelopes, support actors and transport remain separate; three-platform Actions evidence is still required by integration.

- Fixed a strict Clippy assertion in the snapshot delivery regression by using is_empty. All focused debug and release workspace tests passed on the prior frozen head; the fresh head still needs the remaining native gates.

- Added canonical optional movement-result tails to UnitControl and the owner-only snapshot reader. Actual path failure and completion operations record their tick; later move, stop and reaction intents preserve the previous tail. Extended the original command oracle to 58 traces and 259 steps, including 518 recipient movement observations and two retained recovery/replan branches. All 246 prior steps are unchanged apart from added result/recipient observations. Cached snapshot fixtures remain 70 states and 210 recipients. Native verification is pending the managed Rust lane; no complete envelope, wire or ABI change was added.

- Added internal recipient projection of canonical capture-point contest/cut/prerequisite rows, army presets, live support cooldowns and weather values, plus current-position filtered smoke and fire rows. Reused the source-reviewed team visibility helper with an ephemeral observation index, preserving the maintained match grid. The original cached-source fixture now records 70 states and 210 recipient projections. Native verification remains queued; movement result tails, live strikes/covers and the remaining snapshot families stay explicit boundaries.

- Exposed the canonical immutable current-position team visibility predicate for support and recipient producers. Renamed the private visible-enemy-unit collector to distinguish it from point visibility; terrain/fog/range semantics and maintained grid order are unchanged. Caller validation remains required. Native point-predicate acceptance is pending.

- Extended internal ordinary Conquest recipient projections with owner plans, waiting movement orders, production queues and original paid-job identities/status. Added terrain full/delta reads and per-seat fog delivery acknowledgments over canonical observed memory and team fog, collected before the immutable cache. Original JavaScript fixtures record 56 cached states with 168 recipients and 13 delivery steps with 39 recipients. Native verification is pending the shared Rust test lane. Active engineering, aircraft, other modes and remaining snapshot families stay explicit boundaries; no complete message envelope or transport integration was added.

- Reject mismatched or zero canonical unit identities before building recipient snapshot rows.

- Applied the pinned Rust formatter to the new recipient snapshot module.

- Added an internal send-scoped Conquest projection for represented unit rows and recipient-owned economy, technology, rally, weather and finish fields. It reads canonical control, ability, recovery, firing and combat state, preserves the reference cached non-owner flag mask and hides unseen target IDs. An original-source fixture records 44 states and 132 recipient projections, including ally privacy, vehicles, cover, rounding and the distinct weapon/ability cooldowns. Missing canonical metadata returns a typed error; active air, engineering, gates and operatives remain unsupported. Plans, queued orders, terrain/fog, effects, points and the complete snapshot envelope remain pending. Native checks are pending the shared build lane.

- Stacked the checked Conquest command actuator on the reviewed recruitment and recipient-routing checkpoint, retaining its complete command behavior and canonical shared control state. Combined integration checks belong to the shared CI lane.

- Allow 40 minutes for the full three-platform Rust CI job. The combined snapshot frontier reached World-memory tests with no assertion failures before its previous 20-minute limit cancelled all three jobs. Formatting, strict Clippy, the complete debug suite, release FFI build and Linux C replay remain required.
- Included the approved central CI fix `76cbe6d` in the PR #147 refresh, raising the full Rust job limit from 20 to 40 minutes. Preserved additive server, traffic and CI documentation; traffic and ABI 2 source remain unchanged.

- Refreshed PR #147 again after server PR #137 merged into main `a173dc7`. Preserved both additive changelog histories and all traffic code; no Rust conflict occurred. Fresh combined-head platform checks replace the earlier green run.

- Refreshed PR #147 recipient ground traffic onto ABI 2 main `13a8d1f` by a normal merge. Preserved both module exports and design/changelog histories, the published traffic behavior and the exact approved header. Only documentation and module exports conflicted; combined-head platform checks remain pending.

- Verified recipient terrain traffic steering on the Vostro Linux x86_64 lane: 13 focused debug tests, 143 release workspace tests, strict Clippy, formatting and release FFI pass at runtime head 8e812fe. Recorded exact archive/log hashes in DESIGN; World and full match acceptance remain separate.

- Corrected the inherited command fixture’s reserve initializer to include absent supply-rate and cutoff state. The fresh Vostro traffic compile exposed the missing fields before tests; runtime traffic and source captures are unchanged.

- Added borrowed recipient terrain to Match ground traffic steering and waypoint skipping while retaining physical speed and collision checks. The original-source recorder supplies 12 traces, 63 steps and 65 movement calls, including queues, passes, remembered edits and hidden physical contacts. Unit remains the sole owner of traffic and path-cache state; invalid knowledge errors propagate without losing the moving unit. World traffic, terrain effects and full match integration remain separate.

- Refreshed PR #163 onto main a173dc7 with the approved 40-minute CI budget. Its first refreshed Ubuntu and Windows jobs were cancelled after about 20 minutes during tests; a new complete platform matrix is required. Checked withdrawal/core/observer sources remain unchanged, and no required check was removed.

- Refreshed PR #163 after the checked server frontier advanced main to a173dc7. Only documentation histories conflicted; withdrawal, observer buffers/receipts, core and original recorders remain unchanged. Server and ABI 2 sources match current main, and the new combined head requires fresh hosted checks.

- Refreshed PR #163 onto main 13a8d1f while preserving the verified withdrawal, staged observer, route-buffer history and original fixtures. Only additive changelog entries conflicted; the approved ABI 2 header and view calls come unchanged from main. Prior local withdrawal proof remains tied to its recorded heads, and fresh combined hosted checks are required.

- Verified bounded ordinary-Conquest withdrawal on macOS arm64: 28 affected debug checks, all 215 locked release workspace tests, strict workspace/all-target Clippy, formatting and release FFI pass. Original withdrawal replay covers nine traces and 103 transitions plus free-truck cleanup. Runtime is unchanged from the source-reviewed convergence; two restored-scene fixes and one equivalent test assertion were required. Full unit-loop integration and other modes remain separate.

- Replaced the withdrawal retirement replay's redundant map lookup with a key-presence assertion after strict Clippy reported it. This is a test-only expression change; the full release workspace passed before it, and the touched consumer plus strict gates are rerunning.

- Fixed the inherited recovery replay's restored scene after the release suite caught stale startup ability rows at future convoy IDs. Scene reset now clears ability metadata and restored actors receive their canonical defaults. The convoy freshness guard, recovery runtime and original fixture are unchanged.

- Fixed the withdrawal replay's truck setup after native execution caught an unconditional reserve unwrap. Source logistics excludes trucks, so test publication now inserts the prepared reserve row only when eligible. Withdrawal runtime and original expectations are unchanged; combined gates are rerunning.

- Prepared an isolated withdrawal successor with the checked staged-recipient routing provider. Immediate convoy refresh retains the provider's deferred journal receipt and commits it before searching. Withdrawal, route policy, reserves and truck metadata callbacks are unchanged; original-source checks and combined native verification remain required.

- Merged the checked engineering prerequisite into the withdrawal successor, retaining its compiler and fixture repairs while preserving the withdrawal actuator, original recorder and canonical truck callbacks. The engineering provider's existing proof remains tied to its own head; this combined withdrawal checkpoint still needs native verification.

- Shared the actual physical handoff between convoys and withdrawal, allowing another unit to remain garrisoned while the withdrawing unit exits. Recipient observation uses local grids and preserves gameplay grid ordering. Automatic truck publication initializes canonical ability and recovery rows after fresh-ID admission; free-truck retirement removes them and its canonical reserve record. The existing original-hook trace checks birth defaults, and a direct original-source retirement checks cleanup. Four source house exits now keep another squad inside. Native checks remain pending.

- Kept the withdrawal recorder's waiting ability input on rifle squads, whose aimed ability can actually be queued; tank cases retain movement orders. The nine-trace, 103-transition source fixture remains reproducible.

- Integrated source-only ability, recovery and shared field-work ownership into the withdrawal branch, retaining staged recruitment publication and every canonical metadata initializer. Queued ability presence is projected separately from exact movement destinations, so the first forced turn can cancel both without inventing waypoints. Detailed work cancellation calls the engineering owner's shared helper. The original oracle now has nine traces and 103 transitions, including three real paid field admissions that cancel without refunds. Combined native checks are pending.

- Prepared the ordinary-Conquest forced-withdrawal phase over canonical unit controls and reserves. The original source recorder covers six rifle/tank traces and 100 transitions, including retry/escape/hold boundaries, real routes and handoffs, recovery and four house exits. Added source-owned started/retry control fields and preserved live home-search endpoint/failure effects through projected bank probes. Detailed field-work cancellation uses the shared engineering owner; build targets and mass projects remain explicit unsupported inputs. Native verification and final field-owner integration are pending.

- Added canonical ordinary-Conquest ground supply, real safe convoy routes and physical handoff. Native comparisons pass for 233 networks, 39,839 refill rates, 468 routes, 324 handoffs, 63 logistics constructors with 663 reserve records, and three original-hook runtime traces (873 phases, 72 checkpoints). Fourteen affected debug tests and all 137 release workspace tests pass. Independent review fixed route-clear identity changes, invalid initialization publication, lazy recipient reads and ordered danger-view updates. The 468-route source fixture alternates ordinary and danger searches; those searches now retain separate graph caches. Immediate route searches publish endpoint and failure-reset effects, while queued projected searches leave live metadata intact. Timestamp and retry fixtures compare float bits. Fixed merged command/routing exports and fixture fields, and replaced test slice copies after strict Clippy feedback. Actual runtime traces include Move, two waiting destinations, Stop, Resume, support spending and three convoy deaths. Forced withdrawal, World supply and the complete tick remain separate. Stack convergence removes only duplicate predecessor descriptions.


- Refreshed the consolidated server delta, list, backpressure and timing frontier in PR #137 onto ABI 2 main `13a8d1f`. Preserved both changelog histories and all server source, original-source recorders and fixtures. Only additive changelog entries conflicted; fresh combined-head platform checks remain pending.

- Added host tick catch-up with the source's four-tick cap and backlog drop, plus snapshot cadence from rolling timing percentiles. Snapshot phases are recorded only on scheduled snapshot ticks; sustained spare capacity recovers the interval. Timing inputs and counter capacity are checked before mutation. The original-source recorder covers 8 meter traces with 747 samples and 7 clock traces with 34 polls. The combined server checkpoint passes 23 debug tests, 173 release workspace tests, strict Clippy, formatting and release FFI at 315f46a. Actual room-loop wiring remains pending; AI keeps its recorded schedule.

- Integrated the server delta, list and socket backpressure checkpoints with the reviewed core ancestry. All original server tests and source fixtures are retained; final native checks remain pending.

- Added socket-local snapshot backpressure with the source's 256 × 1024 UTF-16-unit limit, one owed catch-up frame and stale-socket callback isolation. Write tickets reject duplicate completion and capacity errors before changing counters. Watcher sockets above 4 MiB receive the original 1013 close decision. The original-source recorder matches 13 traces, 54 callback steps and 12 watcher cases through both mode branches. Native checks and room transport wiring remain pending.

- Added ordinary-room shared wreck/node list versions and World recipient-local list history, composed with the unit delta ledger. Full resync and reconnect reset include lists; invalid frames retain delivery state. List equality compares JSON content without depending on object key order or integer/float spelling, and checked version updates cannot partially overflow. The original-source recorder matches 7 traces and 75 steps, including removal of stale delta flags. Native checks and room snapshot wiring remain pending.

- Added recipient-local unit delta ledgers for changed rows, ordered removals, held fingerprints, full resync and start/reconnect resets. The original source oracle matches 68 traces and 409 frames, including actual recipient snapshots from all 33 authored maps. The ledger accepts already filtered rows and rejects malformed or duplicate rows before changing state. Independent source review is clear; native checks, snapshot production and room simulation remain pending.

- Embedded all 33 original authored maps (1,349,980 JSON bytes) in a separate private server catalogue and added native match construction without Node, filesystem map reads or a reference checkout. Cached validated maps remain immutable; each match gets independent mutable world state. Original mines, materials and triggers are retained. Public map routes still use their filtered assets and refuse editor credential access to private data. Room simulation and generated World startup remain unfinished.

- Allow 40 minutes for the full three-platform Rust CI job. The combined snapshot frontier reached World-memory tests with no assertion failures before its previous 20-minute limit cancelled all three jobs. Formatting, strict Clippy, the complete debug suite, release FFI build and Linux C replay remain required.

- Refreshed the consolidated Rust frontier in PR #119 onto merged ABI 2 main `d88ef6d`. Preserved all core behavior, both changelog histories, the six approved recipient-view calls and the exact header. Only additive changelog entries conflicted; combined-tree platform checks are rerun on the refreshed head.

- Added canonical Match ground reactions, automatic retreat and idle spacing using shared command destinations, owner-known routes, firing targets and combat hit history. Three focused tests pass in debug and release, comparing 51 unchanged-source reaction/retreat cases and checking atomic rejection. Only the missing reaction timer is added to UnitControl. Air, carrier and garrison retreat exits remain explicit unsupported paths. Complete tick hookup remains separate. Adapted routing to canonical ordered-fire iteration and filled absent reserve defaults in the merged command fixture. At checkpoint ab0394d, strict Clippy stopped on two unused helpers in its inherited firing milestone. Final merged checks are pending.
- Preserved both combat and firing defaults in the shared recruitment publication callback, including fresh-ID guards before charging.
- Added one shared field-work cancellation helper for staged transactions borrowing wallet/story and unit state separately. Match delegates to the same implementation, including identity and activity checks before mutation. Native checks remain pending.

- Verified the complete command/firing ancestry after recruitment metadata integration: 155 workspace tests, five focused debug/release tests, strict Clippy, formatting and release FFI build pass. The diff against the reviewed command branch contains only weapon-phase code, publication defaults, fixtures and documentation.

- Initialized canonical weapon targets and timers when Match recruitment publishes a unit, and rejects a stale firing row before payment. The existing recruitment source replay checks default rows immediately after each admitted buy; invalid staging snapshots include firing state.

- Verified the ordinary Conquest weapon/contact phase: three focused tests pass in debug and release against 114 original-source traces and 588 checkpoints, including lower-ID ties and invalid-input atomicity. All 155 workspace tests, strict Clippy, formatting and release FFI build pass. Air, rail, FPS, support, beams and active ability/terrain fire remain separate; wire, ABI and the reference pin are unchanged.
- Verified bounded Conquest ground support against 60 original-source traces and 1,400 checkpoints, including every effect/lifetime transition and unsampled-tick silence checks. Three support, three combat and three firing debug regressions pass; all 158 locked release workspace tests, strict workspace Clippy, formatting and release FFI build pass. Aircraft support and complete tick integration remain separate.

- Fixed the captured-membership prerequisite's building-wreck lifecycle call to pass explicit full-current membership. The original source wreckBuilding uses current units; captured support blast actors remain separate. This closes the first native compile failure, with the 60-trace/1,400-checkpoint source fixture unchanged. Native gates are in progress.

- Closed the support replay consumer gap on unsampled ticks: unexpected effects or premature strike/cover lifetime transitions now fail immediately. This strengthens the same 60-trace, 1,400-checkpoint source fixture without changing runtime code; native proof is pending.

- Fixed support oracle sampling that missed arrival events after repeated floating-point delay subtraction. The original-source recorder now captures every effect, strike activation/removal and cover expiry, with 60 traces and 1,400 checkpoints. Ground runtime code is unchanged from 8604e01; native verification is pending.

- Updated the operative tick replay after central control state gained the reaction timer. Trusted fixture patches now set canonical `UnitControl.react`, and operative rows compare its exact preserved value. Ordinary reaction execution remains unavailable and its timer remains outside this bounded projection. No runtime phase or gameplay state was added; native verification is pending.

- Normal-merged the checked central abilities/World metadata provider 643ad2b into a separate successor of frozen ac43c28. Preserved the sole operative caller and all four stale-ID guards and default publication callbacks for join and respawn. Reaction and World providers remain available components without enabling their missing tick phases. The merged original World memory recorder reproduces four traces and 120 actions while preserving the explicit remembered-wreck arrays. First combined operative native proof remains pending.

- Merged the checked engineering dependency repairs into the separate operative tick assembly through immutable provider 00b6448. Preserved the checked ability/firing bodies and operative caller; carried exact production costs, remembered-wreck collection, World logistics refusal and strict lint fixes. The provider's local native proof does not establish the composed tick; its complete checks remain pending.

- Added explicit captured actor membership for blast damage and source-list terrain casualties while keeping full canonical environment validation and ordinary projectile defaults. Bridge casualties and legacy rubble/blocked-cell checks use captured actors; garrison eviction still uses current units. Independent source review passes; native checks are queued.

- Added a bounded Conquest support actuator for paid artillery, smoke and fighter-cover calls, using canonical wallets, cooldowns, story counters and the OffMap random stream. The original-source recorder checks 36 traces and 540 admission/progression checkpoints. Native checks are queued. Aircraft support, captured-list damage membership and recorded-command integration remain pending.

- Verified the ordinary Conquest weapon/contact phase: three focused tests pass in debug and release against 114 original-source traces and 588 checkpoints, including lower-ID ties and invalid-input atomicity. All 136 workspace tests, strict Clippy, formatting and release FFI build pass. Air, rail, FPS, support, beams and active ability/terrain fire remain separate; wire, ABI and the reference pin are unchanged.

- Fixed the firing oracle retaining consumed ammo in its input record and moving a synthetic target outside the arena. The atomicity assertion compares the existing NaN pace sentinel by bits. Internal shot JSON now matches JavaScript zero serialization while retaining trajectory signs. All three focused native tests pass across 114 source traces and 588 checkpoints; release and workspace checks pass.

- Integrated the reviewed routing and executable command prerequisites for weapon-phase checks. Movement fixtures explicitly leave the newer territorial reserve fields absent. No production rule changed.

- Preflight canonical unit identities, coordinates and terrain indices before projectile iteration, so malformed later contact targets reject before earlier rounds advance.

- Expanded the firing source fixture to explicit area-weapon orders and limited/empty ammunition, covering every represented shooter kind. Rejects malformed timer and XP facts before unit firing changes. Native verification passes.

- Connected the Conquest flight driver to canonical suppression, unit/section damage and terminal terrain/blast effects, preserving contact order, launch delays and retained shooter XP. Added defined lower-ID collision ties, unsupported-mode guards and malformed-flight admission. Weapon updates now retain only scalar facts instead of cloning a unit and its route. The original-source recorder now covers 114 traces and 588 checkpoints with a 64,008-byte compressed fixture. Native differential, expiry and collision-tie checks pass.

- Exposed the canonical target setter inside the core so reaction phases keep shared volley claims consistent when intercepting rally movement.




- Connected ordinary ground and naval target acquisition, aim, cooldowns, per-model fire and physical salvo launches to Match. The Rust replay matches 66 original-source traces across 264 phases, including cover, moving fire, visibility, hold-fire, incoming threats and veterancy. Flights keep immutable launch solutions and shared volley identities. Contact stepping and damage hookup remain in progress; air, rail, operative, beam and active ability/terrain fire are explicitly unsupported by this phase.
- Verified shared finish and the explicit Assault timer/bunker phase: 17 affected debug tests and all 165 locked release workspace tests pass, along with strict workspace Clippy, formatting and release FFI. The original recorder retains 11 traces and 22 phases, with 20 represented checkpoints and two neutral-actor refusals. Full Assault ticking, server admission and three-platform CI remain pending.

- Collapsed the shared finish validation condition after strict Clippy flagged its nested form during the first native gates. Validation order and outcome are unchanged.

- Formatted the independently reviewed Assault finish and actor-rejection checkpoint with the pinned workspace formatter before its scheduled native gates. Source behavior and original fixtures are unchanged; native verification is in progress.

- Corrected Assault finish's shared sample actor guard after independent review: the hidden local-defender sentinel belongs only to World. The original controlled neutral-bunker observation is retained as unrepresented, with sampler and late-phase atomic refusal checks plus a malformed-actor regression. Ordinary commander outcomes are unchanged; no full neutral-actor parity is claimed, and native checks remain pending.

- Shared canonical finish, end reasons and typed source timeline between Conquest and explicit Assault. Assault's late phase now subtracts elapsed simulation time, prioritizes loss of all living bunkers over timer expiry, records a draw when no attacker exists, and freezes its first result and clock. Existing story callbacks and internal results use the same Match state for Assault; generic ticking and other mode actuators remain unsupported. An unchanged-source recorder covers 11 Assault traces and 22 phases; native verification is pending the scheduled build slot.

- Verified the final Assault/World/canonical Match union: 43 original-source starts and 702 units compare deployment, legacy trigger state, combat/firing defaults, control and production rows, terrain logs and structures. All 162 locked release workspace tests, focused debug regressions, strict Clippy, formatting and release FFI pass. The original five-map legacy-trigger rejection and two Clippy style errors found during checks were corrected; full Assault runtime and three-platform CI remain pending.

- Converged Assault startup with the verified World/canonical Match dependency head. Shared publication and final startup initialize existing combat/firing metadata once; recipient routing retains its Conquest guard, and Assault deployment order and filtered capture timestamps remain unchanged. Final combined verification is pending.

- Fixed an overbroad Assault admission guard found by its first native test run: five authored maps with legacy timed triggers now retain the shared scenario state. The original recorder also compares that state; newer authored scenarios remain explicitly unsupported.

- Integrated the coordinated mode-aware control initializer and World usage into Assault prerequisites. Ordinary deployment uses the shared ability-cost policy without enabling mode tick dispatch. Native combined verification remains pending.

- Brought the proven World rail annotation/inference repair and coordinated region accessors into the Assault prerequisite chain, retaining its explicit startup profile and canonical story fields. Combined native checks remain pending.

- Added an explicit Assault startup constructor and canonical defender, attacker, clock and bunker-count state. It normalizes attacker teams, cycles reserved defender spawns, drops VP-only objectives with remapped prerequisites, builds ordered trenches, sandbags, command bunkers and flak before ordinary bases, and preserves source MP and army/weather choices. A pinned original-JavaScript recorder covers 43 starts and 702 units on all 33 authored maps and six synthetic terrains. Focused debug checks, all 162 locked release workspace tests, strict Clippy, formatting and release FFI pass. Generic startup and Conquest phases still refuse Assault; Assault tick, recruitment, finish, scenarios and server delivery remain unfinished.

- Integrated the reviewed explicit World startup feature ancestry into the isolated Assault branch so both mode-specific constructors share one startup plan and publication policy. Combined native verification remains pending.

- Integrated the reviewed shared unit-publication prerequisite into the isolated Assault startup branch, preserving canonical story state and existing recruitment callers. Assault implementation and combined native verification remain pending.

- Replaced capture-only match accounting with the canonical seven source story counters, checked event callbacks and an internal Conquest result projection. Captures use the same state as death, spending/refund, built, support and plane-down callbacks. Prepared updates let recruitment publish story changes infallibly after a checked wallet commit. Seven original-JavaScript traces cover 42 actions, with source death attribution, fallen positions, signed refunds, result rounding and winner gating. Four focused story tests pass in debug and release; finish, point-income and startup tests, strict workspace Clippy and formatting also pass. Full event-site wiring and result transport remain unfinished; no damage-total statistic, dedup rule or wire/ABI field was added.

- Added the native Match Conquest victory phase and finish bookkeeping: team VP in slot order, latest still-held capture location, 0.1 m end rounding, first-winner preservation, reveal and exact Conquest timeline fields. Canonical point accounting now freezes VP and capture story counts after the winner while ownership and manpower can continue. Three focused tests compare 12 original-JavaScript traces (24 assembled-match checkpoints) and invalid-state atomicity; existing startup and point-income tests pass. Other modes, command refusal, remaining story counters, result transport and the full battle loop remain unfinished.
- Added a bounded World startup constructor with canonical home ownership, wallets, HQs, local defenders, fortifications, resource nodes, empty production and rail state, and actual initial visibility. The shared unit factory preserves source order and canonical guard controls; generator random history is retained. Five original-source records cover 2,761 units. Native checks are pending. Logistics-enabled startup, World terrain memory, mode tick phases, commands, trains and server hosting remain explicit boundaries.

- Added read-only ordinary recipient-list batch preparation and checked publication. All requested seats validate before any remembered wreck row changes; stale hull, display, mode or recipient-memory inputs reject without publication. Source replay now exercises the prepared path, with a focused late-seat failure regression written. Native verification remains pending.

- Merged the checked staged-routing provider footprint and test projection corrections into the recipient-list source successor. The provider evidence remains scoped to its recorded head; list and batch consumer native checks remain pending.

- Added an actual-source World neutral wreck row and negative-zero rounding witness to the list replay. The fixture now covers five traces and 92 actions, including the internal neutral-owner sentinel projected as source owner -1; native proof remains pending.

- Reject recipient wreck/node coordinates or wreck rotation whose source tenths rounding would overflow, before observation changes or JSON projection. Added the finite-but-unrepresentable rotation guard to the existing atomicity regression; native proof remains pending.

- Added source-backed recipient wreck, found-mine and World resource-node lists. Full wreck display facts now stay in the single recipient memory beside derived cover queries; missing imported facts reject explicitly. Mine sightings retain discovery order. Prepared ordinary and World observations check the Environment source frame, and malformed visible metadata rejects before memory/Fog updates. The original-source fixture covers five traces and 92 actions; native verification is pending.
- Verified prepared routing sight and cache transactions against 14 original births, 12 prebirth searches and one cross-team reroute. All three provider tests, focused routing and World memory debug tests, 167 release workspace tests, strict Clippy, formatting and release FFI pass. Actual recruitment wallet/story and World training integration remain separate.

- Matched JavaScript JSON number spelling for endpoint wetness values in the shared birth replay projection and removed an unused test import. The first replay otherwise matched the cold-birth view exactly.

- Corrected staged-observer cell validation and source fingerprints to use the canonical unit footprint index type. The first native compile exposed two integer-type mismatches.

- Added a fourth original World birth case with a different team’s warmed vehicle history, four accepted prebirth changes and a postbirth reroute. The recorder now covers 14 births, 12 prebirth searches and one cross-team reroute; native success/abort cache-lifetime checks remain pending.

- Kept World search histories bound to every team array moved by a successful preview, including teams not read in that transaction. Consumer source review found the selected-team-only mapping could discard other warmed incremental histories.

- Corrected the new birth replay to call the canonical byte-based World cell setter. Source recording remains unchanged; native compilation and replay are still pending.

- Checked ordered fire membership and mine ownership/discovery maps before prepared routing commits. Independent source review found these facts can change without advancing a terrain key; rejected preparations retain the original recipient and World ledgers.

- Recorded 13 original birth-sight cases: ten ordinary buys through the original command and three World produce-unit calls, plus eight warmed infantry/vehicle searches across ordered terrain changes. Added native typed-publication, abort, source-frame, cache-identity and journal-trim witnesses. Native execution and independent review remain pending.

- Restricted preview graph rebinding to the selected recipient's exact flags allocation or its matching owned vehicle-clearance arrays. Unmatched and authoritative cache identities remain untouched. Native transaction witnesses follow.

- Added routing-guard search forks that rebind existing recipient terrain identities to preview buffers while preserving prior graph versions and traversal history. Vehicle source identities follow the same mapping. Source recorder and native cache-history checks remain pending.

- Added transactional copies of derived path-search history. Copies retain external terrain identities and rebind navigation graphs to their copied vehicle buffers; aborts can discard the copy while preserving canonical warmed caches. Native cache-history protection remains pending.

- Kept ordinary route fog reads lazy when there are no fires, matching the original filter callback. A prior empty-fire read leaves first birth sight eligible to build fog; a prior fire read retains its cached mask. Original produce-unit proof is being added; native replay remains pending.

- Added borrowed staged sight sources and a recipient component preview that defers terrain acknowledgements until infallible publication. Existing fog and routing keys stay lazy; the matching World preview defers journal trimming. Original-source and native observer verification remain pending. No authoritative unit is inserted during preparation.

- Carried the reviewed local observation-index repairs into all ordinary recipient refresh, point visibility and wreck reads. These queries preserve maintained gameplay bucket order; staged-observer integration and its native regression checks follow separately.
- Added four-owner birth metadata checks to the existing bounded World startup guard fixture, so focused debug protection covers the new publication callback while the complete release suite covers every original World case.

- Extended the existing original World startup replay to require canonical ability and recovery birth defaults for every source unit, alongside combat and firing metadata.

- Integrated canonical ability and recovery state with checked World startup, memory and ground supply. World publication now initializes all four combat, firing, ability and recovery metadata owners, with fresh-identity preflight before insertion. Final combined checks pass: 17 affected debug tests, all 187 locked release workspace tests, strict workspace Clippy, formatting and release FFI.

- Integrated the typed ability-flight launcher with checked World startup, recipient memory and ground supply ancestry. Both source implementations and their publication guards are retained. Final combined checks pass: 13 focused debug tests, all 179 locked release workspace tests, strict Clippy, formatting and release FFI.

- Restored the World-only logistics preflight lost while integrating the Conquest supply adapter. Ordinary Conquest still initializes logistics; World rejects it before creating state, as the existing startup regression requires.

- Integrated the ground supply adapter with checked World startup and memory. World keeps empty convoy/network defaults and its explicit logistics refusal. Final combined checks pass: six affected debug tests, all 177 locked release workspace tests, strict workspace Clippy, formatting and release FFI.

- Added canonical ordinary-Conquest ground supply, real safe convoy routes and physical handoff. Native comparisons pass for 233 networks, 39,839 refill rates, 468 routes, 324 handoffs, 63 logistics constructors with 663 reserve records, and three original-hook runtime traces (873 phases, 72 checkpoints). Fourteen affected debug tests and all 137 release workspace tests pass. Independent review fixed route-clear identity changes, invalid initialization publication, lazy recipient reads and ordered danger-view updates. The 468-route source fixture alternates ordinary and danger searches; those searches now retain separate graph caches. Immediate route searches publish endpoint and failure-reset effects, while queued projected searches leave live metadata intact. Timestamp and retry fixtures compare float bits. Fixed merged command/routing exports and fixture fields, and replaced test slice copies after strict Clippy feedback. Actual runtime traces include Move, two waiting destinations, Stop, Resume, support spending and three convoy deaths. Forced withdrawal, World supply and the complete tick remain separate. Stack convergence removes only duplicate predecessor descriptions.

- Integrated World memory with the canonical command, firing and reaction startup ancestry. Memory journal defaults and bounded World observation behavior are retained. Final local checks pass: 24 focused debug tests, 170 locked release workspace tests, strict Clippy, formatting and release FFI; hosted platform checks remain pending.

- Kept the new validation note scoped to World recipient memory and its release FFI check; earlier generator evidence is unchanged.

- Verified owner-bound World knowledge on the merged startup head: nine core debug tests, two World memory debug tests and all 164 locked release workspace tests pass, including 120 original-source actions, journal/revision atomic guards and hidden-knowledge checks. Strict workspace Clippy, formatting and the release FFI build pass. World battle-loop, commands, full snapshots and wire integration remain unfinished.

- Merged the checked final World startup dependency into the recipient-memory branch, preserving canonical combat/firing fields, empty memory, uncontested regions and journal reset. The prior memory head passes six core tests and both 120-action debug/hidden-knowledge tests; combined release gates follow.

- Recorded the expanded four-trace World knowledge evidence: 120 actions, 27 route reads, 16 terrain deliveries, nine region reads and six wreck reads. Core atomic guards and startup checks pass; full memory replay, release and strict lint checks remain pending.

- Strengthened the World original-source recorder with an authored hidden mine during reveal and a wreck removed outside current sight, then revisited. The four traces now contain 120 actions; native replay remains pending.

- Delegated World wreck discovery and removal to the shared current-position visibility predicate, removing its private copy. World ghost removal retains its distinct source close-range rule. Native replay is pending.

- Exposed the canonical immutable current-position team visibility predicate for support and recipient producers. Renamed the private visible-enemy-unit collector to distinguish it from point visibility; terrain/fog/range semantics and maintained grid order are unchanged. Caller validation remains required. Native point-predicate acceptance is pending.

- Made the World delivery cursor branch explicit after strict Clippy rejected an unnecessary unwrap; full and incremental read ordering is unchanged. The corrected wreck oracle reproduces four traces and 119 actions.

- Fixed the World oracle's remembered-wreck iterator projection to record actual rows instead of an empty iterator object. Native replay already matched the first terrain, identity and route fingerprints; corrected wreck records are being replayed next.

- Completed the atomic guard fixture setup with the ordinary loader's required capture point. The World source recorder also retains signed-label membership maps and adds a nonmultiple-dimension region-lock trace after the startup fixture changed shape. Native checks remain in progress.

- Corrected the source-written operative admission regression to use an absent historical ID when checking required retained firing/combat metadata. The earlier future ID only exercised allocator bounds; native verification remains pending.

- Added source-written native tests for the operative tick composition: all 576 recorded operations and 506 actual ticks, exact represented state and 10 Combat draws, plus malformed admission, retained death metadata, queued-order preservation and direct clock-headroom checks. Support timers remain in the comparison. Native execution is pending; grenade settlement and ordinary jump/crouch body interoperability remain outside this checkpoint.

- Connected the source operative respawn, early unit turn and ordered death hooks in a separate Conquest tick composition. Boundary joins enter prior poses, and operative turns skip ordinary timers. Replaced the earlier unconnected-actor refusal regression with a real queued-join phase test. The provider recorder reproduces 15 traces, 576 operations and 506 original ticks; combined native replay remains pending.

- Connected canonical support cooldown and cover decay after projectiles and before living weather, preserving negative cooldowns and radio ownership before point updates. Active strikes and aircraft remain unavailable. A borrowed ordered boundary iterator rejects queued Support before consuming any input or changing payment, timers or the clock; a focused regression also protects future-boundary admission. Native verification is pending.

- Merged the reviewed operative turn provider and verified effect ancestry into a separate tick composition. Preserved the canonical ability/recovery publication defaults, checked buff/AP launch rules, current engineering/input paths, captured burning and pre-drop cleanup. The additive provider and composed tick still await native verification.

- Consumed the engineering provider's concrete compiler and fixture repairs through immutable source head 96710f5. The checked ability fixture already had the smaller macro projection and keeps that body. No additional tick phase was enabled; first provider and combined native proof remain pending.

- Connected the real ordinary field-work actuator between autocast and aimed ability/fire in the staged tick. Recorded Dig, accepted Move/Stop/Ability cancellation and retry-limit drop use the canonical descriptor and request scheduler. The actual-step recorder now covers eleven traces, 2,185 ticks and 120 checkpoints, including four paid trench cells completing at ticks 61, 122, 183 and 244; all ten prior traces are unchanged. Combined native validation remains pending.

- Guarded unconnected operative unit execution before clock advancement, including an actor created by a recorded boundary join. A focused queued-admission regression checks the committed join remains visible while the staged runner faults before applying ground phases or retrying. Other missing phases and server match start remain explicit.

- Merged the immutable source engineering and recorded-input provider into a separate tick composition. Preserved the checked ability selection/identity guards and fixture projections, captured burn actors and pre-drop cleanup while retaining the provider's actual engineering body and shared recruitment transaction. Provider and combined native proof remain pending.

- Expanded the unchanged original-step tick recorder to ten traces, 1,940 ticks and 102 checkpoints. New cases protect boundary grenade launch/ticket expiry and paid infantry reinforcement on ticks 40 and 80, with exact ability/recovery rows and wallet/story charges. The eight earlier traces are unchanged. Native comparison of this assembly is pending.

- Connected checked ordinary Conquest ability timers, autocast, aimed execution and grenade tickets to their ordered tick sites. Prepared recovery runs healing before point supply and reinforcement afterward. Paid field jobs still refuse before advancing the tick until their actuator is integrated; other unavailable systems and server start refusal remain explicit. Combined native proof is pending.

- Integrated the checked canonical ability, recovery and provision providers into the separate tick assembly, retaining the existing point-phase split and one metadata initialization per starting unit. Individual provider checks do not establish combined tick readiness; ordered phase wiring and combined native proof remain pending.

- Added pre-drop ability, recovery and paid field-work cleanup for ordered retirement. Every captured potential unit is checked before removal, including live garrisons; each actual final unit loses those sidecars before leaving Game while Combat metadata remains for flights. A focused regression covers later-live-row rejection and retained shooter XP. Combined native verification is pending.

- Connected staged tick burning to its captured late actor list while retaining complete current-unit environment validation. Later births will miss that direct fire beat; garrison eviction still reads current units. Combined provider integration and native checks remain pending.

- Merged the captured fire and damage actor prerequisites into a separate staged tick assembly. Frozen PR #134 is unchanged; provider integration and combined native checks remain pending.

- Verified the staged Conquest command, route, environment, weapon and retirement assembly on the Mac: 17 focused debug tests, all 155 workspace release tests, strict Clippy, formatting and release FFI build pass. Eight original-source traces cover 1,825 ticks and 79 checkpoints, including contact damage, a casualty at tick 483, bounty/story and continued simulation. Independent source re-review is clear. Remaining actuators stay explicit and server match start remains refused.

- Replaced the unsigned fire/flood cadence expression with the standard multiple-of check required by strict Clippy, preserving its every-tenth-tick timing. Removed repeated routing and command design sections introduced by the staged ancestry merge.

- Attached ordered ordinary Conquest retirement to the staged tick through the reviewed combat adapter, followed by canonical death story and removed-route retention before capture/income. Eight actual-source traces now cover 1,825 ticks and 79 checkpoints, including a rifle casualty at tick 483, exact bounty and continued simulation. Combined native validation is pending; recovery, convoy and operative lifecycle integration remain explicit.

- Connected reviewed Conquest weapon timers, per-unit target/launch actions and post-separation flight/salvo steps to the staged tick. Prior poses include boundary command effects before clock advancement. Seven actual-source traces now record 1,025 ticks and 64 checkpoints, including opposing squads receiving suppression and damage with the recorded Combat random stream. Combined native validation is pending; abilities, air/rail, riders and ground terrain effects remain explicit gaps alongside the other unavailable phases.

- Assembled the reviewed firing, recruitment and command ancestry with the staged Conquest tick adapters, preserving canonical metadata initialization and the owned phase loop. Combined native checks remain pending.

- Updated the Conquest parity evidence for the source-written command, route and environment assembly, distinguishing its six original-step traces and independent source review from pending combined native checks and remaining actuators.

- Strengthened the actual-step command trace so its first short Move completes before a queued Move resumes inside tick two. The fixture now checks both previous-clock boundary timestamps and current-clock queued-order timestamps, alongside deterministic input-key ordering.

- Attached early building-section reconciliation, section/wreck debris and late fire/flood phases to the staged tick, using the canonical environment seed, IDs, smoke lifetime and combat attribution. Expired smoke is removed after burning, so it still blocks a same-tick ignition cloud. A sixth actual-step trace exercises flame escape, spreading fire, smoke decay and the shared environment stream; the source fixture covers 1,020 ticks and 59 checkpoints. Combined native validation remains pending.

- Attached recorded boundary commands, the path scheduler and per-unit waiting-order/attack-move phases to the staged tick. Orders keyed to T apply at clock T-1, with real recipient-bound movement recovery searches afterward. A fifth actual JavaScript `step` trace adds ordered Move, Stop, queued Move and attack-move input; the source recorder now covers 1,000 ticks and 50 checkpoints. Combined native validation is pending. Automatic reactions and recipient-memory traffic steering remain explicit unavailable phases.

- Replaced the tick runner's batch movement call with a live unit loop in ID order. Newly allocated units can enter the same tick, and each unit retains the suppression factor captured before its timers decay. Command, reserve and firing adapters can attach at their source positions. Native regression checks for this assembly are pending the shared build slot.

- Added a staged deterministic Conquest tick runner for the clock, maintained grid, weather, vision, movement, crowd separation, point economy and victory. Four actual JavaScript `step` traces compare 800 friendly-match ticks and 40 checkpoints across all army sizes. Split point supply from capture/income so late wreck terrain cannot retroactively change the earlier supply beat; the existing combined phase keeps its atomic behavior. Reports list unavailable phases while the remaining Match adapters are connected; server match start remains refused.

- Added Match-owned observed terrain and remembered wreck routing for ordinary Conquest. Current-position discovery, cached fire fog, row revisions, outbox order, same-key bunker fields and live wetness match 162 original-source actions, 44 route views, eight searches and four wreck cover queries. Fixed same-key wetness staleness found in independent review. Debug/release tests, startup regressions, strict Clippy and formatting pass. Lifecycle callers retain a removed unit before another route read; wrecks require canonical IDs. Command/tick/convoy integration, World memory and wire/ABI changes remain separate; MOV-29 and MAP-100 stay in progress.

- Added the executable Conquest movement command phase over the canonical Match queue and control rows: Move, attack-move, Stop, stance validation, eight waiting orders and real recipient-bound route searches. The original JavaScript recorder supplies 56 traces and 246 steps, including malformed whole orders, forced supply holds, garrison exit and deferred retries. Three focused native tests pass in debug and release, including two original recovery/replan branches, ordering and counter-exhaustion guards. Empty replans retain the old route. Automatic reactions, aircraft, other command kinds, wire and C integration remain separate.

- Added the shared combat metadata prerequisite for command recent-hit queries, matching the combat lane state at c5c1383. The command phase does not duplicate hit memory.

- Added the current Match visibility, hull/footprint range and line-of-sight query used by attack-move. Weapon target selection, firing and projectile execution remain in progress.

- Added one canonical Match control row for aim, ability and retreat switches, attack intent, facing and waiting orders. Startup prepares the rows from unit definitions; recruitment can stage them before charging. Command execution is the next part of this lane, and no wire or C interface changed.

- Added canonical chosen-target and weapon-timer state to Match for the firing integration. Unit health and position, command aim and combat hit history retain their existing owners; the firing phase is still in progress.
- Added captured-list burning so late-born units miss the current direct fire beat, while complete live context still validates every unit and handles garrison eviction. Structural and legacy rubble effects receive the same captured actors. The source fixture now records 47 traces and 262 actions, with all 44 prior traces unchanged; new cases include an actual Para arrival, current garrison eviction and legacy fire expiry. Native verification remains pending the shared build slot.

- Added explicit captured actor membership for blast damage and source-list terrain casualties while keeping full canonical environment validation and ordinary projectile defaults. Bridge casualties and legacy rubble/blocked-cell checks use captured actors; garrison eviction still uses current units. Independent source review passes; native checks are queued.
- Added checked absolute World journal cursors and prefix trimming, with an explicit zero-epoch startup reset that preserves ordinary journal drains. World runtime now owns lazy shared team terrain memory, stable accepted-row revisions, separate commander delivery and route cursors, and canonical region contested state. Native integration and original-source verification are pending.

- Fixed the missing rail track-position type annotation found by the first World native compile. Added checked World region/economy projections and optional rail/station snapshot fields with atomic post-rails row annotation after the original startup oracle found missing metadata. Mutable-terrain callers still need to invoke the explicit projection hook. Updated the crafted source case to test floating-column lookup on nonmultiple dimensions; full native acceptance remains pending.
- Integrated World startup with the reviewed command, firing and reaction ancestry, preserving canonical publication defaults and both sets of evidence. The merged local checks pass: 20 focused debug tests, 166 locked release workspace tests, strict Clippy, formatting and release FFI. Hosted platform checks remain pending.

- Verified the merged bounded World constructor with 160 locked release workspace tests, strict Clippy, formatting and release FFI. Five original startups cover 2,761 units, canonical combat/firing metadata, home ownership, visibility, terrain log order and rails; all 63 ordinary startup records remain unchanged. Parity rows stay in progress for live World and server integration.

- Formatted the new World firing metadata assertions with the pinned Rust formatter.

- Compared every World startup unit's canonical combat and firing metadata with the original source, including local defenders. Removed only duplicate notes introduced by the dependency merge; existing entries remain intact.

- Preserved reviewed canonical combat, firing, environment, routing, tick and story defaults when integrating World startup. World publication initializes combat and firing metadata for every actor; ordinary execution guards remain unchanged.

- Corrected the spawn oracle total to include the six Classic/World control cases. All source row comparisons passed; the old final count assertion expected 769 instead of 775 spawns.

- Documented the checked regional lookup and explicit post-rails snapshot projection boundaries, including the first native log failure and remaining mutable-terrain hook consumers.

- Reused the shared mode-aware control initializer for World startup and removed its private ability-cost lookup. Guard overrides stay canonical. The merged native spawn and startup checks pass.

- Fixed the missing rail track-position type annotation found by the first World native compile. Added checked World region/economy projections and optional rail/station snapshot fields with atomic post-rails row annotation after the original startup oracle found missing metadata. Mutable-terrain callers still need to invoke the explicit projection hook. Updated the crafted source case to test floating-column lookup on nonmultiple dimensions; the final merged constructor checks pass.

- Added a bounded World startup constructor with canonical home ownership, wallets, HQs, local defenders, fortifications, resource nodes, empty production and rail state, and actual initial visibility. The shared unit factory preserves source order and canonical guard controls; generator random history is retained. Five original-source records cover 2,761 units and commander research initialization. Native debug and release checks pass. Logistics-enabled startup, World terrain memory, mode tick phases, commands, trains and server hosting remain explicit boundaries.

- Connected full generator output to typed World map inputs, retaining authored landmark tags, region and cell biomes and ordered rail metadata. The generated-to-loader test compares physical terrain flags, house kinds, health and wear against original static initialization.

- Added pure World biome dressing, towns, church/factory/mine-head landmarks and ordered rail overlays after base geography. Scenery uses independent recorded-seed streams; rails draw nothing. Original source fixtures record 20 Huge/Massive cases with scenery enabled and disabled, including 741 landmarks, 1,032 stations and 1,238 lines containing 140,906 raster cells. All 20 cases and 80 dressed seed/settings replays pass the debug and release generator checks, including geography isolation, wide connectivity and home-space invariants. Match setup, visibility delivery and rail operations remain separate.
- Adapted bare World geography to the agreed landmark and region-biome input fields, supplying empty landmarks and absent biome hints for this partial generator stage.

- Connected base World geography to the agreed typed map-loader input, preserving terrain, home hints, regions, territory labels and waterway metadata. Native version 1 explicitly leaves biomes, landmark layers and rails absent.

- Added pure seeded base World geography for Huge and Massive maps: relief, rivers and tributaries, lakes and crossings, regions, roads, woods, town blocks, homes, names and weighted territories. Ten bare-geography maps match pinned JavaScript fingerprints and metadata; 80 source stress settings reproduce twice and meet wide-route connectivity, channel and home-space checks. Generation consumes one recorded Terrain-stream seed and uses core math. Biomes, landmark dressing, rails, World match setup and client delivery remain unfinished.
- Added generated World map validation and loading through the authoritative map path and typed generator handoff, with immutable ordered geography beside canonical mutable terrain. The existing oracle now has 138 cases and 58 static states, preserves 105 earlier records, and adds bare/dressed Huge/Massive worlds plus malformed region/home/layer/connectivity cases. Empty World metadata now returns Invalid, and defensive numeric/text/bounds/biome checks reject malformed source values. Ordinary Match startup refuses World maps; bounded external file loading stays in simtest. World mode startup, rail algorithms, scenarios, wire and ABI changes remain separate.

- Added typed World size, region, immutable geography and terrain inputs for the native generator-to-loader handoff. Validation and mutable World initialization follow separately; no wire or ABI interface changes. Region biome labels and explicit landmark building tags now accompany the typed handoff.
- Added the native Match Conquest victory phase and finish bookkeeping: team VP in slot order, latest still-held capture location, 0.1 m end rounding, first-winner preservation, reveal and exact Conquest timeline fields. Canonical point accounting now freezes VP and capture story counts after the winner while ownership and manpower can continue. Three focused tests compare 12 original-JavaScript traces (24 assembled-match checkpoints) and invalid-state atomicity; existing startup and point-income tests pass. Other modes, command refusal, remaining story counters, result transport and the full battle loop remain unfinished.

- Connected Conquest point supply, capture and income to the assembled Match, using the tick's ordered unit list and one canonical objective/reserve state. Eight original-source traces compare 72 phases across all armies, allied and enemy teams, disconnection, supply obstruction, post-decision VP freezing and units spawned during a tick. Capture timestamps follow source winner gating; malformed input leaves objectives and wallets unchanged. This phase does not advance the clock or implement the remaining match systems.

- Added canonical objective state and standalone capture-point and point-supply phases. Four focused tests compare 214 original-JavaScript capture traces (1,165 checkpoints) and 223 supply states, including exact capture progress, event order and control/reached masks. Preserved allied ownership, sequential prerequisites, forced-reserve guards, circular safe zones, MOVE-only supply seeds and square point-connectivity checks. Inputs are validated before objective mutation. Match scheduling, story application, income, refill networks and win/loss integration remain unfinished; no ABI or wire interface changed.
- Added shared mode-aware UnitControl initialization using compiled ability costs, and selected it from the staged factory's actual Game mode. The original spawn oracle preserves all 55 earlier scenarios and adds six Classic/World spawns for absent, paid and free abilities. This source-only prerequisite still awaits native verification; World startup can remove its private cost lookup.
- Reserved a fixed internal World local-defender actor identity outside commander slots. World team and alliance queries recognize that actor without adding a player seat or wallet; ordinary invalid owner behavior is unchanged. The explicit World constructor and guarded publication are now verified within their bounded startup scope.

- Added shared mode-aware UnitControl initialization using compiled ability costs, and selected it from the staged factory's actual Game mode. The original spawn oracle preserves all 55 earlier scenarios and adds six Classic/World spawns for absent, paid and free abilities. The merged native checks verify all 775 spawn rows; World startup uses this shared initializer.

- Preserved canonical recruited combat defaults through the shared publication callback when integrating the reviewed combat ancestry. Fresh combat identities reject before payment; production stepping remains under implementation.
- Preserved recruited combat metadata in the shared publication callback and rejected occupied combat IDs before charging during integration.
- Included the approved central CI fix `76cbe6d` in the PR #147 refresh, raising the full Rust job limit from 20 to 40 minutes. Preserved additive server, traffic and CI documentation; traffic and ABI 2 source remain unchanged.

- Refreshed PR #147 again after server PR #137 merged into main `a173dc7`. Preserved both additive changelog histories and all traffic code; no Rust conflict occurred. Fresh combined-head platform checks replace the earlier green run.

- Refreshed PR #147 recipient ground traffic onto ABI 2 main `13a8d1f` by a normal merge. Preserved both module exports and design/changelog histories, the published traffic behavior and the exact approved header. Only documentation and module exports conflicted; combined-head platform checks remain pending.

- Verified recipient terrain traffic steering on the Vostro Linux x86_64 lane: 13 focused debug tests, 143 release workspace tests, strict Clippy, formatting and release FFI pass at runtime head 8e812fe. Recorded exact archive/log hashes in DESIGN; World and full match acceptance remain separate.

- Corrected the inherited command fixture’s reserve initializer to include absent supply-rate and cutoff state. The fresh Vostro traffic compile exposed the missing fields before tests; runtime traffic and source captures are unchanged.

- Added borrowed recipient terrain to Match ground traffic steering and waypoint skipping while retaining physical speed and collision checks. The original-source recorder supplies 12 traces, 63 steps and 65 movement calls, including queues, passes, remembered edits and hidden physical contacts. Unit remains the sole owner of traffic and path-cache state; invalid knowledge errors propagate without losing the moving unit. World traffic, terrain effects and full match integration remain separate.

- Allow 40 minutes for the full three-platform Rust CI job. The combined snapshot frontier reached World-memory tests with no assertion failures before its previous 20-minute limit cancelled all three jobs. Formatting, strict Clippy, the complete debug suite, release FFI build and Linux C replay remain required.

- Refreshed the consolidated server delta, list, backpressure and timing frontier in PR #137 onto ABI 2 main `13a8d1f`. Preserved both changelog histories and all server source, original-source recorders and fixtures. Only additive changelog entries conflicted; fresh combined-head platform checks remain pending.

- Added host tick catch-up with the source's four-tick cap and backlog drop, plus snapshot cadence from rolling timing percentiles. Snapshot phases are recorded only on scheduled snapshot ticks; sustained spare capacity recovers the interval. Timing inputs and counter capacity are checked before mutation. The original-source recorder covers 8 meter traces with 747 samples and 7 clock traces with 34 polls. The combined server checkpoint passes 23 debug tests, 173 release workspace tests, strict Clippy, formatting and release FFI at 315f46a. Actual room-loop wiring remains pending; AI keeps its recorded schedule.

- Integrated the server delta, list and socket backpressure checkpoints with the reviewed core ancestry. All original server tests and source fixtures are retained; final native checks remain pending.

- Added socket-local snapshot backpressure with the source's 256 × 1024 UTF-16-unit limit, one owed catch-up frame and stale-socket callback isolation. Write tickets reject duplicate completion and capacity errors before changing counters. Watcher sockets above 4 MiB receive the original 1013 close decision. The original-source recorder matches 13 traces, 54 callback steps and 12 watcher cases through both mode branches. Native checks and room transport wiring remain pending.

- Added ordinary-room shared wreck/node list versions and World recipient-local list history, composed with the unit delta ledger. Full resync and reconnect reset include lists; invalid frames retain delivery state. List equality compares JSON content without depending on object key order or integer/float spelling, and checked version updates cannot partially overflow. The original-source recorder matches 7 traces and 75 steps, including removal of stale delta flags. Native checks and room snapshot wiring remain pending.

- Added recipient-local unit delta ledgers for changed rows, ordered removals, held fingerprints, full resync and start/reconnect resets. The original source oracle matches 68 traces and 409 frames, including actual recipient snapshots from all 33 authored maps. The ledger accepts already filtered rows and rejects malformed or duplicate rows before changing state. Independent source review is clear; native checks, snapshot production and room simulation remain pending.

- Embedded all 33 original authored maps (1,349,980 JSON bytes) in a separate private server catalogue and added native match construction without Node, filesystem map reads or a reference checkout. Cached validated maps remain immutable; each match gets independent mutable world state. Original mines, materials and triggers are retained. Public map routes still use their filtered assets and refuse editor credential access to private data. Room simulation and generated World startup remain unfinished.


- Allow 40 minutes for the full three-platform Rust CI job. The combined snapshot frontier reached World-memory tests with no assertion failures before its previous 20-minute limit cancelled all three jobs. Formatting, strict Clippy, the complete debug suite, release FFI build and Linux C replay remain required.

- Refreshed the consolidated Rust frontier in PR #119 onto merged ABI 2 main `d88ef6d`. Preserved all core behavior, both changelog histories, the six approved recipient-view calls and the exact header. Only additive changelog entries conflicted; combined-tree platform checks are rerun on the refreshed head.

- Preserved recruited combat metadata in the shared publication callback and rejected occupied combat IDs before charging during integration.
- Refreshed the consolidated Rust frontier in PR #119 onto merged ABI 2 main `d88ef6d`. Preserved all core behavior, both changelog histories, the six approved recipient-view calls and the exact header. Only additive changelog entries conflicted; combined-tree platform checks are rerun on the refreshed head.

- Added canonical Match ground reactions, automatic retreat and idle spacing using shared command destinations, owner-known routes, firing targets and combat hit history. Three focused tests pass in debug and release, comparing 51 unchanged-source reaction/retreat cases and checking atomic rejection. Only the missing reaction timer is added to UnitControl. Air, carrier and garrison retreat exits remain explicit unsupported paths. Complete tick hookup remains separate. Adapted routing to canonical ordered-fire iteration and filled absent reserve defaults in the merged command fixture. At checkpoint ab0394d, strict Clippy stopped on two unused helpers in its inherited firing milestone. Final merged checks are pending.
- Verified the read-only mass-project tick helper at `914efe7`: four focused debug guards, all 214 locked release workspace tests, strict Clippy, formatting and release FFI passed after both-profile package cleans. Independent copied debug and release binaries each passed the four guards. The seven-case, 193-step source oracle is verified; its native sole-runner replay remains separate.

- Source review closed two preclock gaps: paid descriptors now enforce the existing six-cell executor bound, and potential queued new members reserve cached crew capacity except when the next tick performs the source twentieth-tick recount. Added source-counter and malformed-descriptor guard coverage; native execution remains pending.

- Added an unmodified full-step source oracle for shared projects: seven cases, 25 actions, 193 steps and 215 snapshots verify payment once, joins/sweep timing, late dead-worker removal, Stop without refund, completion and real retry-limit-one route failure. Four native admission guards and the sole-runner replay specification are written; native execution and full tick composition remain pending.

- Added read-only mass-project tick admission for current actor order, canonical membership and paid jobs, waiting Join shape, source clock/counter capacity and the ordinary Conquest boundary. It preserves stale-project command denial and leaves the early recount and per-unit work phases with the sole tick owner; native verification and full-step fixture evidence are pending.

- Shared mass projects pass native differential checks at `0f17e93`: 168 supported plans, 30 segment prices and 23 actual Match traces (131 actions), plus atomic admission guards. The final 13 focused debug checks, all 210 release workspace tests, strict Clippy, formatting and release FFI passed; independent source review and four debug plus four release replays passed. Full tick assembly, previews, recipient works rows, fill, concrete and construction remain separate.

- The first shared-project native proof passed 13 focused debug checks and all 210 release workspace tests. Strict Clippy then found five style-only issues in the new runtime/tests; these were corrected before the fresh final gates.

- The existing command replay now restores its directly recorded entrenchment fields through the real project owner before Move/Stop cancellation. This preserves the source fixture while protecting the new membership validation; unused project imports found during compilation were removed.

- Shared project segment prices now accept source cell counts beyond six; the first native source replay exposed an unsupported cap, including the existing seven-cell and eight-cell price fixtures.

- Joined the checked ordinary engineering provider and its evidence-only handoff into the shared-project branch. The ordinary provider passed seven focused debug checks and 206 release workspace tests; the new project code has also passed its fresh native gates recorded above.

- Separated failed Dig route cleanup from accepted replacement cancellation. A retry-limit drop removes only the paid job and Dig flag, preserving shared-project membership, cached active timing and the paid wallet; the queue-owner source review found the earlier full-cancellation mismatch. The actual unreachable-route source trace and native replay now verify that distinction.

- Connected typed Entrench intent to the existing recorded queue and shared field-work owner. New and allied joins stage control changes, queued joins retain project identity, per-unit allocation rechecks sight and pays the buildable segment, and waiting plans read real unpaid/active work. Native/source component replay passes; full tick assembly remains separate, and construction, fill and concrete stay explicit exclusions.

- Joined the real engineering/input source ancestry into the isolated mass-project checkpoint, preserving its singular paid-job cancellation and the checked ability/recovery defaults. The ordinary provider and combined mass-project checks now pass; full runner assembly remains separate.

- Added source-order mass field-work patterns and shared project identity to the single FieldWorksRuntime owner. Paid segments use proportional prices and the existing canonical Dig/terrain execution; cancellation removes membership and its flags synchronously without refund or eager source-counter changes. Typed Match command and native component checks now pass; complete tick assembly remains separate.

- Verified the bounded Conquest ability/recovery provider at exact runtime/test head `1f9a16b`: 13 core debug checks (four ability, two recovery), three firing and two recruitment debug checks, all 177 locked release workspace tests, strict Clippy, formatting and release FFI. Independent source and debug/release replay checks pass. Added phase API documentation and kept full tick/engineering/other-mode/ABI/transport parity in progress; final evidence commits preserve Rust/harness trees.
- Apply the reviewed 40-minute Rust CI limit to PR #157 after all three prior jobs explicitly exceeded 20 minutes. Keep every check and all commander runtime/fixtures unchanged; push a fresh combined head instead of retrying the cancelled run.

- Bring merged server frontier main `a173dc7` into the bounded commander stack without changing commander bodies. Preserve additive design and changelog histories. The prior three-platform run stopped at the actual 20-minute job limit; a fresh matrix with the reviewed timeout correction remains required.

- Refresh the bounded commander and provider stack onto main `13a8d1f`, retaining both reaction and logistics exports and their existing parity progress. Commander, Cover and source fixture bodies are unchanged from checked `be1cb2c`; the approved ABI 2 wrapper is identical to main. Earlier 25 debug and 227 release results remain attributed to `e7f1b1f`; fresh combined-head platform checks are pending. The human commander continuation remains separate.

- Verified the coherent commander consumer on the Mac at `e7f1b1f`: all 227 locked workspace release tests, 25 focused debug tests, strict all-target Clippy, formatting and the release FFI build pass. The proof covers bounded opening and holder decisions, later research admission, paid Germany MG purchase and next delivered movement, and real Cover job cleanup. Full AI, broader shopping, construction, mass-project Cover and hosted or Unreal acceptance remain pending.

- Name the AI test comparator tuple type required by strict all-target Clippy, preserving the exact waypoint and command comparison.

- Remove two unnecessary staged Buy adapter borrows found by strict Clippy after all 227 combined workspace release tests passed. Final exact-head checks are pending.

- Fix the staged Buy rollback witness to send actual source Move order rows through the canonical parser, so it warms and compares real command routes.

- Correct the paid Dig fixture direction projection to use its scalar type.

- Fix command proof readers to allow movement-only setup rows and compare paid Dig numbers with the original JSON integer spelling. Native commander execution and policy replay checks pass; remaining combined checks are pending.

- Fix the coherent commander proof union by keeping one copy of the paid-work cancellation and AP refusal tests, and importing the routing version type used by recruitment tests.

- Combined the checked staged observer footprint and birth replay repairs with the coherent commander proof successor. Policy and source scenario files remain unchanged; native checks of this combined consumer are pending.

- Connected manual aimed replacement to real paid field-work cancellation without a refund, and rejected unrepresented build or mass-entrench projects before control writes. The original ability recorder now has 36 traces (157 actions), with a separate unsupported-project boundary and a written cancellation regression. Native proof remains pending.
- Verified the coherent off-map provider on Mac Apple Silicon at code `eaf358c`: all 223 locked release workspace tests, strict workspace/all-target Clippy, formatting and release FFI build pass. Affected debug evidence is split: 25 tests at `e5a954a` plus the corrected coupled replay at `eaf358c`, with unchanged production code. The replay matches 4 original scenes, 1,603 checkpoints and 432 read-only preclock guards. Native fixes concerned test macro compilation and absent/numeric readback only. Full AIR caller and current mass-support migration remain separate.

- Corrected the coupled replay's source-number encoding after the labelled native failure reached a present traffic wait value. Present traffic wait and optional shot/anti-tank-hit ticks now use the same exact-bit comparison as their native fields; absent optional ticks stay absent. Runtime and original Source fixtures are unchanged.

- Added the field path and native value to the coupled replay's numeric type failure, after the next native run reached an unlabelled comparison unwrap. All bit comparisons and Source expectations remain unchanged.

- Corrected the coupled replay's unset-pace readback after its first native execution. The shared unit factory deliberately uses NaN for the prototype's undefined pace; the comparison now preserves that absence while keeping exact bits for present values. Production code and the original Source fixture remain unchanged.

- Set the support-coherence integration test's macro recursion limit to 256, as recommended by the actual compiler failure. Restored the exact original flat projection after two insufficient factoring attempts; the limit affects test compilation only, with no production, Source fixture or assertion changes.

- Factored aircraft and mission readback out of the support actor projection after the native retry located a remaining nested JSON macro expansion limit. This is a test-only compiler repair with identical fields and Source expectations.

- Split the support-coherence replay's actor JSON projection into bounded objects after its first native compilation exceeded the macro recursion limit. All compared fields, production code and Source fixtures remain unchanged.

- Migrated the inherited recorded-gameplay replay's strike readback to canonical `Game.strikes` and exact support timing. The Source recorder and expected fixture are unchanged; this removes the old `SupportState.strikes` interface from the coherent provider's tests.

- Reject stale aviation/AA metadata at shared smoke/drop IDs before support advances or publishes Para actors. Independent review found that an orphan AA cadence could otherwise attach to a fresh ground actor; the no-write regression now covers this owner.

- Composed the checked aircraft and engineering providers for off-map support. Aircraft and Para publication now check and initialize canonical ability/recovery rows, support exposes read-only next-clock admission, and its AA facade calls the single aviation actuator. A new unchanged-source recorder covers 4 coupled scenes, 1,603 checkpoints and 1,484 phase calls. Native successor verification is pending.

- Prepared a separate composition of checked aircraft and engineering providers for off-map support. Retained aircraft command preflight and ground field-work cancellation, all canonical startup metadata, and exact pending-drop kinds in shared recruitment admission. World initializes an empty aviation owner without enabling its aircraft phases. Combined native verification remains pending.

- Verified the bounded on-map aviation component on Vostro Linux x86_64 at code head d159ca0: nine focused debug tests, all 174 release workspace tests, strict workspace/all-target Clippy, formatting and release FFI build pass after both profile cleans. Native replay matches all 18 aircraft constructors and 42 traces with 3,410 checkpoints. The proof required two test-literal fixes and two equivalent supply-test wallet-copy fixes, with no runtime or fixture changes. Recorded-command, aircraft retirement and sole tick integration are separate native-pending continuations; automatic, ground-target and area aircraft weapons remain unsupported.

- Verified the crater arithmetic repair together with the checked aircraft context on Mac Apple Silicon at code 76c817d. The original oracle passes 48 environment traces and 261 actions; mandatory environment/terrain tests pass all five cases in debug and release, including former Int8 overflow and extreme slopes. Independent copied binaries pass five tests in each profile. All 184 release workspace tests, strict workspace/all-target Clippy, formatting and release FFI build pass. No source repair was needed during this proof, and the retained aircraft hooks remain separate from production tick integration.

- Verified the coherent aircraft provider, recorded commands, firing context, retirement and tick hooks on Mac Apple Silicon at code d0e54d1: all 19 focused debug tests, all 184 release workspace tests, strict workspace/all-target Clippy, formatting and release FFI build pass. Independent copied binaries pass all 19 debug tests. The owned phase consumer matches 10 original full-step traces, 4,972 steps and 9,965 aircraft/AA calls. Fixed a replay-only negative-HP publication error by applying incoming corpse HP after valid birth; production runtime and expected fixtures are unchanged. Sole Match tick consumption and automatic, ground-target or area aircraft weapons remain unfinished.

- Fixed the aircraft retirement replay's negative-HP scene construction after its first native failure. The consumer now publishes a valid fresh unit and then applies incoming corpse HP, matching the original spawn-then-patch sequence. The production publication guard and retirement fixture are unchanged; renewed coherent aircraft native gates remain pending.

- Added aircraft phase hooks for the sole Match tick owner, pure next-clock turn/AA/retirement admission and shared AA prepare/apply arithmetic. The original full-step recorder captures 10 traces, 4,972 steps and 9,965 aircraft/AA calls; an unobserved replay agrees after every step. It retains complete source unit, player, event and projectile witnesses and verifies that aircraft skip ordinary suppression and general timers. Native phase consumers replay held commands on the existing queue and compare every owned phase without copying aircraft or AA results. Native execution and the sole tick owner's integration are pending; automatic, ground-target and area aircraft weapons remain explicit unsupported phases.

- Admitted owned aircraft as ordinary firing context at their source off-map bases and during entry or return. Aircraft require canonical sortie, combat, firing and control metadata; ordinary actors keep their map bounds. Prior-pose capture now validates context before writing. The original whole-step recorder covers 12 aircraft cases and 24 before/after contexts with no generic flights or shots. Added focused context and atomic-refusal tests; native checks and tick integration remain pending.

- Added the mixed aircraft and dead tank regression for the shared terrain admission repair. Four malformed terrain cases now protect the clock, actors, wallets, metadata, World, environment seed and next ID before either prospective admission or retirement can write. Original retirement regeneration still checks seven cases; native execution is pending.

- Widened crater height and neighbor-slope subtraction before storing terrain, fixing Int8 overflow at minimum height and extreme neighboring levels. Four unchanged-source traces cover both overflow paths and ordinary upper-level digging; all 44 existing traces remain unchanged. Source replay now checks 48 traces and 261 actions. Native regression execution remains queued.

- Reject malformed live terrain shapes in shared environment admission before retirement removes actors or debris changes terrain. Present optional arrays must match the grid; flat height remains supported. Added a focused rejection test covering 21 shape failures and absent optional layers. Source review and formatting are checked; native execution is pending.

- Prepared ordinary retirement for registered aircraft and sparse ground AA metadata, replacing the blanket aircraft refusal that also rejected living actors. Added a read-only prospective-clock admission using the real aviation registry and copied environment seed/ID values. Dead aircraft create no hull, preserve queued AA events and retain Combat/Firing source rows; the existing death-story consumer remains singular. Seven original retirement cases include finite off-map Base aircraft and a real AA kill followed by one bounty/death tally. Two focused native tests are written; execution remains pending. No tick or interface changes.

- Restored the source's forced-unit stance exclusion after independent command review caught an overbroad eligibility arm. The source names legacy command alternatives, while actual stance commands use t=stance and remain excluded. Added the real forced-ground stance regression; the command oracle now passes 71 traces and 147 checkpoints. Native command proof remains pending.

- Connected bounded aircraft Move/Attack/Stop/Escort/Retreat and hold-fire controls to the existing recorded command dispatcher. Prepared aircraft selections validate before convoy, supply or control writes; aircraft branches bypass ground routes and recipient Fog reads. The unchanged source command oracle records 70 traces and 145 checkpoints, with distinct cleanup, clamping, target denials and mixed selection behavior. Queued aircraft, automatic/ground weapons and ground branches of the new variants remain explicit unsupported phases. Source/native queue and atomicity consumers are added; native proof remains pending.

- Replaced two inherited supply-test wallet copies with equivalent to_vec calls after Vostro's strict Clippy rejected the iterator spelling. Runtime and fixtures are unchanged. The prior aviation checkpoint passed nine debug tests and every release workspace test; renewed Clippy, formatting and FFI gates remain pending.

- Fixed two aircraft AA test duration literals rejected by the first Vostro compilation. They now use Rust's required 0.05 spelling. Runtime and source fixtures are unchanged; no native tests ran before that compiler failure, and the renewed native proof remains pending.

- Consumed the independently reviewed building-wreck lifecycle compile repair: this caller explicitly passes full-current membership, as the original source does. Ground support gates passed on the provider; this aviation/command continuation still awaits its own native proof.

- Fixed the pending aviation consumer's raw JSON number comparison: integral source numbers and Rust floating representations now compare exact f64 bits, with only JSON zero normalization. Canonical state bit strings remain exact. Runtime and the 18-constructor/42-trace/3,410-checkpoint fixture are unchanged; native proof remains pending.

- Added a bounded on-map aviation actuator with canonical staged aircraft publication, held patrol/escort and fighter air-target missions, flight/orbit/home/rearm transitions, and continuous AA over captured shooters and fresh grid targets. The unchanged prototype oracle records 18 constructors, 42 traces and 3,410 checkpoints, including exact grid-order ties and every effect call. Independent review fixed a killed fighter firing later in the same AA phase. Native validation, automatic/ground aircraft weapons, retirement and tick/recorded-command integration remain pending.

- Added an explicit staged aircraft spawn path while retaining ordinary UnsupportedAir admission. Shared unit defaults and scatter are factored once; aircraft still scatter before their authoritative air-base override and start parked with auto-retreat off. The unchanged source oracle records 18 aircraft constructors. Native validation and actual sortie/AA runtime remain pending.

- Added actual paratrooper admission and delivery through current-position visibility, pending population and shared prepared unit publication, with canonical reserves/combat/firing metadata. All eight off-map support kinds now have source actuators. The source oracle passes 268 traces and 5,922 checkpoints, including multi-flak ammunition/forced-stranded states and carrier/rider strafing order. Fixed the ordinary Conquest Default mode alias. Native differential verification and complete tick hookup are pending; continuous anti-air against on-map aircraft remains an explicit unsupported sortie prerequisite.

- Strengthened aircraft oracle sampling to capture actual arrival, payload, interception and removal events, continuing through recon and fighter-cover expiry. The source recorder passes 188 traces and 4,212 checkpoints. Native proof remains pending.
- Exposed the canonical immutable current-position team visibility predicate for support and recipient producers. Renamed the private visible-enemy-unit collector to distinguish it from point visibility; terrain/fog/range semantics and maintained grid order are unchanged. Caller validation remains required. Native point-predicate acceptance is pending.

- Integrated the source-stable canonical reserve preparation prerequisite for paratrooper publication. The aircraft continuation and this combined ancestry remain native-pending; existing ground proof remains frozen separately.

- Added source-work aircraft payloads for recon, strafing, bombing and dive strikes through canonical combat, flak ammunition and crater mutation. The unchanged prototype oracle passes 188 traces and 2,820 checkpoints, including interception and actual visibility readbacks. Native differential checks, paratrooper publication and complete tick hookup remain pending.

- Integrated the immutable prepared-publication prerequisite into the separate aircraft support continuation. Ground support verification remains on its unchanged frozen candidate; this combined continuation has no native proof yet.

- Started the aircraft support continuation with one canonical Game strike geometry and runtime timer owner, exact pending-drop metadata and source-order recon interception. Payload expansion and original-source/native proof are in progress; the verified-source ground checkpoint stays frozen separately.

- Extracted canonical single-target generic hurt for FPS and other direct effects, retaining source damage reductions and rider disembarkation without projectile armor, shooter XP or radial impulse. Hurt records keep the contact position before rider movement; explosions add radial impulse afterward. The shared source diff is independently reviewed; native regression verification is pending.
- Added canonical ordinary-Conquest ground supply, real safe convoy routes and physical handoff. Native comparisons pass for 233 networks, 39,839 refill rates, 324 handoffs, 63 logistics constructors with 663 reserve records, and three original-hook runtime traces (873 phases, 72 checkpoints). Final route metadata and cache repairs are awaiting the next native check. Independent review fixed route-clear identity changes, invalid initialization publication, lazy recipient reads and ordered danger-view updates. The 468-route source fixture alternates ordinary and danger searches; those searches now retain separate graph caches. Immediate route searches publish endpoint and failure-reset effects, while queued projected searches leave live metadata intact. Timestamp and retry fixtures compare float bits, and merged command/routing fixtures include current reserve and smoke fields. Actual runtime traces include Move, two waiting destinations, Stop, Resume, support spending and three convoy deaths. Forced withdrawal, World supply and the complete tick remain separate.

- Combined the checked engineering provider fixes with the separate commander proof successor while retaining the staged Buy body and existing Cover, research and shopping policy fixtures. Combined source review and native checks are pending.

- Added a bounded Germany commander MG purchase through the real typed Buy and canonical publication provider. Two original-source scenarios cover four delivered frames and seven waypoint draws, including actual newborn movement and refusal after the seat becomes away. Native checks are pending; broader shopping, construction and full AI remain outside this checkpoint.

- Combined the immutable staged Buy and observer provider ancestry with the isolated commander shopping follow-up. Buy/publication and observer bodies remain unchanged; field work and the single command queue retain their current owners. Combined native checks are pending.

- Added a bounded later commander research prefix through the existing typed command queue. Four actual-source scenarios span eight delivered frames and 12 waypoint draws, covering pending HQ labs, repeated missing-Armory refusal and fractional-wallet snapshot precision. Native execution remains pending; construction, shopping and full AI remain outside this checkpoint.

- Applied the canonical engineering owner's compiler boundary repairs in the isolated Cover union: public recruitment error paths, optional damage actor context and ordered pending-cell fixture projection. The newer checked recovery health and ability fixture bodies were retained. Native proof of this combined checkpoint is pending.

- Fixed duplicate retreat-denial definitions introduced by the Cover dependency merge and let queued Cover inherit a preceding aimed ability's HUD anchor. A real rifle ability trace raises the command fixture to 91 traces and 331 steps. Accepted Cover also clears inert aimed-action metadata with its cancelled aim. Source review caught these integration defects before native testing.

- Cover now cancels real paid Dig through the sole field-work owner without refunds and clears a garrison squad's orders while keeping it in its house. Queued admission and unsuccessful cover holds retain jobs. Five original-source traces bring the command fixture to 90 traces and 329 steps; native proof is pending. Construction and mass-entrenchment projects remain explicitly refused.

- Combined the checked ability and recovery cancellation hooks with the Cover field extension. Recruitment keeps its existing guarded publication; native checks of this combined ancestry remain pending.

- Combined the checked engineering and recorded-input ancestry with queued Cover in its separate field cleanup checkpoint. The canonical command union retains both Cover and Dig; staged observation and cache provider bodies remain unchanged. New integration native checks are pending.

- Bound the Cover path-cache fork to its selected recipient preview through the shared 6d5f1e4 guard, preserving both unrelated warmed graph history and matching selected terrain identities. Native checks are pending.

- Added queued infantry Cover to the existing unit order queue, keeping the last waiting order, path endpoint or current unit position as its display anchor. Cover terrain is chosen only when the order starts. Added 14 original-command traces and 51 steps, bringing the oracle to 85 traces and 312 steps. Native checks are pending. Active job and garrison handling remain unsupported.

- Staged Cover recipient routing, Fog and terrain acknowledgments until the selected batch passes every path identity and publication check. Failed batches discard their own path scratch; successful actual path searches commit observations even when the resulting path is empty. Added a pending-terrain refusal and same-clock Move regression. Native proof remains pending.

- Merged the canonical World recipient and staged observer prerequisites into the isolated Cover continuation. Provider bodies remain unchanged; combined native validation is pending.

- Extended the immediate Cover source oracle with mixed retreat/no-cover and wrong-kind selections, plus riding, operative and forced-supply refusals. The original command body now records 71 traces and 261 steps. Native comparison and the staged recipient-observation integration are still pending.

- Preserved moved gameplay bucket order during Cover recipient refresh and full wreck observation, using the narrow source corrections from 0b397d3, ada6c4 and 7699d8c. Added a maintained ordinary/heavy bucket Cover regression with a later path-capacity denial and checked path identity before a route refresh. Native proof remains pending.

- Fixed holder policy validation so an already covered or entrenching squad near a remembered house refuses the unimplemented garrison decision before committing private memory or RNG. Two new original-thinker cases bring the AI oracle to 62 cases with 270 waypoint draws; native comparison remains pending.

- Added immediate infantry Take Cover through the existing recorded command queue and quiet commander holder policy. The original thinker oracle now has 60 cases with 270 waypoint draws; ten actual Cover command cases extend the existing command oracle to 66 traces and 256 steps. Native checks are pending. Queued Cover, active job cancellation and garrison handling remain unsupported; funded fortification and nearby-house holder choices are refused by this bounded policy.

- Reject an exhausted signed Match clock before the opening commander can queue an unrepresentable next tick or publish a delivered-view marker. The terminal-clock guard leaves policy memory, RNG and pending commands unchanged.

- Retained the source holder's pending cover order in the AI fixture alongside the 55 movement cases and 270 waypoint draws. The comparator covers opening movement only; holder cover and garrison orders remain unported rather than disappearing from the recorded source log.

- Kept the opening commander's fallback vision query on a fresh temporary spatial index, preserving the maintained gameplay index while applying the source vision phase. Recipient-routing index preservation is being verified in the FPS integration lane.

- Added a bounded native Conquest opening commander: detached recipient observations, source point scores and cover waypoints, fixed per-seat scheduling, isolated seeded draws and typed movement orders through the canonical Match queue. Economic, combat, camera, World and complete-match AI behavior remain pending; no wire or C interface changed.
- Verified prepared routing sight and cache transactions against 14 original births, 12 prebirth searches and one cross-team reroute. All three provider tests, focused routing and World memory debug tests, 167 release workspace tests, strict Clippy, formatting and release FFI pass. Actual recruitment wallet/story and World training integration remain separate.

- Matched JavaScript JSON number spelling for endpoint wetness values in the shared birth replay projection and removed an unused test import. The first replay otherwise matched the cold-birth view exactly.

- Corrected staged-observer cell validation and source fingerprints to use the canonical unit footprint index type. The first native compile exposed two integer-type mismatches.

- Added a fourth original World birth case with a different team’s warmed vehicle history, four accepted prebirth changes and a postbirth reroute. The recorder now covers 14 births, 12 prebirth searches and one cross-team reroute; native success/abort cache-lifetime checks remain pending.

- Kept World search histories bound to every team array moved by a successful preview, including teams not read in that transaction. Consumer source review found the selected-team-only mapping could discard other warmed incremental histories.

- Corrected the new birth replay to call the canonical byte-based World cell setter. Source recording remains unchanged; native compilation and replay are still pending.

- Checked ordered fire membership and mine ownership/discovery maps before prepared routing commits. Independent source review found these facts can change without advancing a terrain key; rejected preparations retain the original recipient and World ledgers.

- Recorded 13 original birth-sight cases: ten ordinary buys through the original command and three World produce-unit calls, plus eight warmed infantry/vehicle searches across ordered terrain changes. Added native typed-publication, abort, source-frame, cache-identity and journal-trim witnesses. Native execution and independent review remain pending.
- Bound detached recruitment search history to the routing owner’s preview buffers before search. Exact recipient identities retain incremental graph history, while failed previews still leave canonical caches unchanged. Native and birth-oracle checks remain pending.

- Restricted preview graph rebinding to the selected recipient's exact flags allocation or its matching owned vehicle-clearance arrays. Unmatched and authoritative cache identities remain untouched. Native transaction witnesses follow.

- Added routing-guard search forks that rebind existing recipient terrain identities to preview buffers while preserving prior graph versions and traversal history. Vehicle source identities follow the same mapping. Source recorder and native cache-history checks remain pending.
- Applied detached search-cache publication to the public component recruit actuator too, so late transaction errors preserve canonical graph history through both purchase entry points. Native checks remain pending.

- Preserved warmed canonical path caches when a staged recruitment preview fails. Searches now run on the approved derived-cache fork and publish it only on success; the late-story regression also checks a same-clock reroute against a branch that never attempted the preview. Native checks remain pending.

- Added transactional copies of derived path-search history. Copies retain external terrain identities and rebind navigation graphs to their copied vehicle buffers; aborts can discard the copy while preserving canonical warmed caches. Native cache-history protection remains pending.

- Kept ordinary route fog reads lazy when there are no fires, matching the original filter callback. A prior empty-fire read leaves first birth sight eligible to build fog; a prior fire read retains its cached mask. Original produce-unit proof is being added; native replay remains pending.
- Scoped the canceled-preview regression query borrows before extracting cache identity, preserving the actual RouteQuery lifetime and releasing recipient reads before the mutable transaction. Native execution remains pending.

- Corrected the new canceled-preview regression to inspect actual TerrainView buffer/version fields and import its private field-split type. Source review found these compile-visible test defects before native checks.

- Connected admitted Conquest rally purchases to the canonical prepared birth observer. Receipt and Fog publication now follow wallet/unit/story preflight, while rejected previews discard derived path scratch. A late-story regression checks observation and four-metadata atomicity; native and birth-oracle proof remain pending.

- Joined the source-written prepared-observer dependency to recorded recruitment while retaining canonical combat, firing, ability and recovery ownership. This consumer checkpoint awaits source and native proof.

- Added borrowed staged sight sources and a recipient component preview that defers terrain acknowledgements until infallible publication. Existing fog and routing keys stay lazy; the matching World preview defers journal trimming. Original-source and native observer verification remain pending. No authoritative unit is inserted during preparation.

- Carried the reviewed local observation-index repairs into all ordinary recipient refresh, point visibility and wreck reads. These queries preserve maintained gameplay bucket order; staged-observer integration and its native regression checks follow separately.

- Kept the new validation note scoped to World recipient memory and its release FFI check; earlier generator evidence is unchanged.

- Verified owner-bound World knowledge on the merged startup head: nine core debug tests, two World memory debug tests and all 164 locked release workspace tests pass, including 120 original-source actions, journal/revision atomic guards and hidden-knowledge checks. Strict workspace Clippy, formatting and the release FFI build pass. World battle-loop, commands, full snapshots and wire integration remain unfinished.

- Merged the checked final World startup dependency into the recipient-memory branch, preserving canonical combat/firing fields, empty memory, uncontested regions and journal reset. The prior memory head passes six core tests and both 120-action debug/hidden-knowledge tests; combined release gates follow.

- Recorded the expanded four-trace World knowledge evidence: 120 actions, 27 route reads, 16 terrain deliveries, nine region reads and six wreck reads. Core atomic guards and startup checks pass; full memory replay, release and strict lint checks remain pending.

- Strengthened the World original-source recorder with an authored hidden mine during reveal and a wreck removed outside current sight, then revisited. The four traces now contain 120 actions; native replay remains pending.

- Delegated World wreck discovery and removal to the shared current-position visibility predicate, removing its private copy. World ghost removal retains its distinct source close-range rule. Native replay is pending.

- Exposed the canonical immutable current-position team visibility predicate for support and recipient producers. Renamed the private visible-enemy-unit collector to distinguish it from point visibility; terrain/fog/range semantics and maintained grid order are unchanged. Caller validation remains required. Native point-predicate acceptance is pending.

- Made the World delivery cursor branch explicit after strict Clippy rejected an unnecessary unwrap; full and incremental read ordering is unchanged. The corrected wreck oracle reproduces four traces and 119 actions.

- Fixed the World oracle's remembered-wreck iterator projection to record actual rows instead of an empty iterator object. Native replay already matched the first terrain, identity and route fingerprints; corrected wreck records are being replayed next.
- Verified the ordinary Match digging provider on macOS arm64: seven focused debug tests, all 206 release workspace tests, strict workspace/all-target Clippy, formatting and the release FFI build pass. Independent copied-binary replay passes both Match digging tests and both primitive tests. Actual unit-loop/server integration remains a separate pending proof.

- Resolved strict compiler-lint findings in the engineering proof tree: redundant copies, casts and reference layers, independent ability fixture flags, and the existing optional delivery-cursor branch. The full release workspace suite passed before this cleanup; all required gates are rerunning at the final code checkpoint.

- Fixed the inherited World memory recorder to collect remembered-wreck iterators as arrays before JSON serialization. Source regeneration verifies four traces and 119 actions; only the collection projections changed. Runtime memory and cache behavior are unchanged.
- Restored the World-only logistics preflight lost while integrating the Conquest supply adapter. Ordinary Conquest still initializes logistics; World rejects it before creating state, as the existing startup regression requires.

- Integrated the ground supply adapter with checked World startup and memory. World keeps empty convoy/network defaults and its explicit logistics refusal; final combined native checks remain pending.

- Carried the checked ability-flight recorder prerequisites: direct-launch cases use the actual catalog ability range, and actor inputs preserve the source incoming-hit sentinel. The old inputs placed short-range abilities outside the unchanged source phase guard and replaced the hit sentinel with null. Runtime defaults and geometry are unchanged.
- Fixed the production differential fixture’s paid-job cost projection to compare MP and Fuel by IEEE bits on both sides. This removes the JSON integer-versus-float mismatch found in the coupled engineering release run without changing production arithmetic or runtime behavior.

- Carried the routing owner’s all-team World buffer mapping repair and 14-case original birth fixture into both consumers. The real training replay keeps its three-case scope; provider cross-team success/history coverage remains separately labeled, with native checks pending.

- Added the existing flight-fixture comparison path to numeric mismatch diagnostics so the coupled native proof can identify missing represented values directly. Core release tests passed before the inherited simtest comparison stopped.

- Corrected the inherited non-finite aimed-command guard to retain the source follow reset on a blocked command. Its full snapshot still verifies unchanged work, wallet, terrain and random state; the valid unsupported-project refusal remains unchanged.

- Joined the checked ordinary-launch buff/AP provider dependency after the coupled release replay found the missing flight payload adjustment. The source multiplier, suppression, rate, naval AP restriction and deferred AP consumption retain their reviewed behavior and launch-refusal guard.

- Carried the verified provider repair for ordered ability refusal results into the engineering union after its release replay exposed lost ineligible selections. Fixture visibility lists now meet the canonical sorted recipient contract. The existing field-work cancellation remains singular and unchanged.

- Removed a duplicated smoke-duration field from an inherited routing fixture. The release workspace compiler exposed the duplicate after the focused engineering and command tests passed.

- Updated inherited native fixture consumers for the complete damage ordering context and ordered pending-cell set. The recovery fixture keeps the existing full actor list, and recruitment snapshots preserve the same cell contents. Native proof is restarting after these test compiler errors.

- Split the existing ability fixture control projection into a local JSON value to fit the macro recursion limit when the engineering library tests compile. The represented fields and expected fixture values are unchanged.

- Repaired the engineering union compiler boundaries: recruitment errors use the existing public re-export, section retirement supplies the source full-list ordering option, and recovery validates optional section maxima before arithmetic. The first native compile exposed these inherited mismatches; the coupled proof is restarting at the repaired checkpoint.

- Corrected the engineering replay to the coordinated command constructor and checked excluded work through parse plus dispatch. Queued digs and known excluded forts are represented inputs whose dispatcher returns unsupported. Native execution remains pending.

- Joined the typed Dig dispatcher and canonical request/cancellation hooks into the engineering proof tree. Added unchanged-state checks for queued digs and excluded fort kinds at the parser boundary. Native execution remains queued.
- Corrected inherited ability and recovery fixture constructors to use the checked command owner’s explicit 4,096-order capacity and tick-one queue initialization. Their former Default calls did not exist on this combined ancestry. Native verification remains pending.

- Preserved invalid-coordinate refusal precedence for typed aimed abilities over the new unsupported-project preflight. The existing project-boundary regression now includes a nonfinite typed aim; raw JSON behavior is unchanged. Native proof remains pending.

- Fixed manual unload to retain missing cargo IDs until the source early-loop prune, preserving occupied seats and cargo flags between those phases. Added an actual-source unload-before-prune trace after independent review found the gap. Native verification is pending.

- Integrated the captured-membership prerequisite's building-wreck lifecycle correction, passing explicit full-current membership as the original wreckBuilding does. Carrier behavior and its source fixture are unchanged; native verification remains pending.

- Kept carrier per-unit validation local to its actor, carrier and live cargo while command admission still preflights all current units. Added a 4,096-entry cargo resource bound without changing ground-carrier seat rules or the source fixture.



- Applied the ability owner’s narrow paid-work cancellation fix to the Dig integration. Accepted manual aimed abilities remove the canonical job without refund; unsupported project state rejects before selection writes. Updated the original-source fixture and retained focused paid-work and refusal regressions. Native proof remains pending.

- Updated the command replay’s restored digging state to create a canonical field-work descriptor through real placement preparation. Its existing Move and Stop checkpoints now also require descriptor cancellation, replacing the stale activity-only test setup. Native replay remains pending.

- Documented the ordinary Dig dispatcher and scheduler boundary with 12 reproducible source traces and 47 actions. Native execution and unit-loop integration remain pending.

- Connected ordinary Dig to the single recorded command dispatcher and real path-request goal/drop hooks. Accepted Move and Stop cancel canonical field work synchronously; queued digs and excluded fort kinds remain explicit. Invalid cancellation state propagates through the existing checked path API. Source/native replay verification remains pending.

- Staged ordinary field-work admission beside the existing recorded input ancestry. Shared routing-part helpers retain local observation indexes, constructor state remains singular, and the initial input proof head stays unchanged. Combined source/native verification remains pending.

- Joined canonical ability/recovery defaults and stale identity guards to World construction and training publication, with the owning production agent’s approval. Existing source-constructor and training regressions check fresh rows and aborted completions. Combined native proof remains pending; World gameplay dispatch is not claimed.

- Added mixed handler replay and forward/reverse arrival tests through the real Match command queue. Per-operation snapshots compare represented canonical values and float bits; source reaction timers are explicitly excluded. Native execution remains pending.

- Captured 24 mixed recorded gameplay operations with 23 unchanged original JavaScript handler calls, including same-batch purchase/ability, research, support, movement and trusted companion inputs. The fixed-seed 328,556-byte fixture regenerates exactly on x64 Node 24.21.0. Host ownership checks are labeled separately; native replay remains pending.

- Documented the single recorded gameplay dispatcher, source command boundary, canonical transaction ownership and safe internal companion journal binding. Combined native and room integration remain unfinished.

- Routed source Tech inputs (tier, inf, guns and armor) through canonical research admission in the recorded command dispatcher. Lab, wallet and MP-spent publication share the production guard; denied research uses the existing exact source reasons. Source and native mixed-input proof remain pending.

- Strengthened companion stale-metadata regression snapshots to include full represented units, controls, companion registry, metadata, wallets and random-stream state, plus ordered, unordered, heavy and owner spatial queries. Native checks remain pending.

- Reserved canonical ability/recovery identities before companion Join or any respawn batch publishes, and initialized their exact source defaults in both publication callbacks. Added recorded-queue ownership and away-seat checks plus stale metadata atomicity coverage. Native checks remain pending.

- Added recorded Buy and trusted companion Join/Input dispatch to the existing command queue. Journal identities are nonzero integers with fixed safe registry keys; raw JSON cannot create companion bindings. Purchase denials retain production precedence, including invalid explicit makers. Combined source fixtures and native verification remain in progress.

- Combined recorded-buy owned routing and story preflight with canonical ability/recovery publication and stale-row admission. Combined native verification remains pending.

- Combined Ability and Autocast with the single recorded command enum, retaining Support dispatch. Fresh recruitment prepares canonical ability and recovery defaults beside combat and firing, with stale-row rejection before payment. Ability native proof remains pending.
- Joined the source-reviewed owner-bound recorded-buy wrapper to the production callbacks, preserving spending, combat/firing freshness and the separate observation index used by denied purchases. Combined native verification remains pending.

- Added Match research admission with canonical wallet/lab/spending guards, early research advancement and source-positioned single-building training publication. Conquest explicitly refuses nonempty queues; legal World queues use actual region ownership and remembered routing. A real-constructor source recorder covers five cases, 54 actions, 12 commands and three full ticks, with native checks limited to production phases. Aircraft, logistics-enabled completion and remaining mode/dispatcher integration stay explicit boundaries; native verification is pending.

- Joined the source World-memory producer for queued-training routing, retaining checked ordinary recipient evidence and the separate World native acceptance boundary. No live-terrain fallback was added.

- Split canonical production into early research and staged single-building training operations, retaining component advance and its original-source traces. Research admission now holds wallet and lab mutations until an explicit commit, so Match can preflight spending records. Focused source-backed tests cover both schedules and dropped admission/completion guards; native verification is pending.

- Corrected the spawn fixture total from 769 to 775 after adding six mode-aware control cases. The World owner found this stale assertion during native verification; the source records and gameplay values are unchanged.

- Preserved canonical story, environment, tick, recipient, combat and firing state when joining World startup to the checked Match ancestry. World births initialize fresh combat and firing rows through the shared publication callback; native union checks remain pending.

- Joined the World region startup context to the production integration ancestry while preserving canonical combat, firing and environment ownership. Native checks for this source union remain pending.
- Fixed recorded buys advancing recipient memory before source purchase refusal. Purchase, actual producer placement and publication preflight now precede routing, which runs only for the staged unit's emitted rally. The recorder observes actual source reads and preserves all 33 prior buy outcomes. A source garrison-exit regression distinguishes the correct remembered `O` cell from the `.` frozen by a premature read. Staged birth sight contribution still needs its routing adapter; native verification is pending.

- Fixed refused recorded buys with rallies sorting maintained gameplay grid buckets during recipient refresh. Visibility and remembered-wreck queries now use a separate current-position observation index, following the checked FPS correction. A focused denial regression preserves both ordinary and heavy moved-bucket order. Removed the stale claim that recruitment spending still needed integration; native checks remain pending.

- Exposed the canonical owner-bound recorded-buy actuator through the Rust API so it can be verified before input-dispatch integration. Its gate, routing and transaction behavior is unchanged; the C ABI and wire interfaces are unchanged.

- Fixed crate-local recorded-buy test imports found by independent source review before the first native compile. Combat, firing and path-status assertions now resolve within the core crate. Native verification remains pending.

- Added recorded-buy replay coverage using the existing six original-source traces and 33 commands, now recording source MP-spending counters. Owned routing, denial outcomes and fresh combat/firing publication are compared without a second fixture; atomic tests cover stale metadata, story preflight and blocked seats. Rust verification remains pending.

- Added an internal recorded-buy actuator that gates canonical finish and seats, borrows owned recipient routing through disjoint recruitment fields, and preflights exact MP-spending story updates before payment. Combat and firing rows remain canonical publication callbacks. This source prerequisite awaits native verification and the recorded command consumer.

- Preserved both fresh combat and firing identities and their default publication callbacks when joining the checked firing ancestry to prepared publication. Combined production-lane validation remains pending.
- Documented the checked regional lookup and explicit post-rails snapshot projection boundaries, including the first native log failure and remaining mutable-terrain hook consumers.

- Reused the shared mode-aware control initializer for World startup and removed its private ability-cost lookup. Guard overrides stay canonical. Native proof of this updated startup dependency is pending.

- Refreshed the consolidated Rust frontier in PR #119 onto merged ABI 2 main `d88ef6d`. Preserved all core behavior, both changelog histories, the six approved recipient-view calls and the exact header. Only additive changelog entries conflicted; combined-tree platform checks are rerun on the refreshed head.

- Added canonical Match ground reactions, automatic retreat and idle spacing using shared command destinations, owner-known routes, firing targets and combat hit history. Three focused tests pass in debug and release, comparing 51 unchanged-source reaction/retreat cases and checking atomic rejection. Only the missing reaction timer is added to UnitControl. Air, carrier and garrison retreat exits remain explicit unsupported paths. Complete tick hookup remains separate. Adapted routing to canonical ordered-fire iteration and filled absent reserve defaults in the merged command fixture. At checkpoint ab0394d, strict Clippy stopped on two unused helpers in its inherited firing milestone. Final merged checks are pending.
- Merged the published quiet-snapshot evidence into the verified active-list delivery, preserving every tested Rust and harness file. The draft now has a real quiet-provider ancestor; broader staged-observation and World-memory prerequisites remain explicit, and convergence with the newer root stack is separate.

- Verified canonical recipient lists and bounded ordinary active-list snapshots on the Mac at compiled 48c7e15: 12 affected snapshot debug tests, all 213 release workspace tests, strict Clippy, formatting and release FFI pass. Runtime-identical 4140ae0 also passed 25 focused debug tests. Source evidence covers five list traces and 92 actions, 11 active frames and 33 full recipient results, alongside the existing quiet and delivery fixtures. World full envelopes, active actors and transport remain separate.

- Rewrote the active-list rejection regression's indexed wreck loop as an enumerated iterator after strict Clippy flagged it. Assertions and runtime behavior are unchanged; the first combined candidate passed all 25 focused debug and 213 release workspace tests before that lint failure.

- Adapted the convoy routing consumer to the recipient observation context and sole Environment metadata owner, preserving its immediate receipt commit. Static list/snapshot readiness review found the old helper signature still in that caller; convoy behavior and source fixtures are unchanged. Combined native verification remains pending.

- Extended the bounded Conquest seat snapshot with canonical remembered wrecks and discovered mines. The original-source fixture adds 11 frames and 33 complete recipient results covering visibility, removal, rediscovery, moving debris and discovery order. Every seat's actor, terrain and list producer admits before remembered state or delivery changes; regressions cover a later seat's missing wreck metadata and invalid terrain. Adapted the recovery mine writer to the sole ordered discovery owner. Combined native verification remains pending.

- Integrated the coordinated source-only ordinary list batch preparation API into active snapshot prerequisites. All-seat list replacements remain unpublished until producer/source/prior-memory checks finish; independent review and native verification remain pending for this union.

- Preserved the independently reviewed, Vostro-verified quiet snapshot constructor, actor-order and ordinary logistics startup repairs in the separate active-list extension. The active-list dependency union still needs its own native proof.

- Integrated the source-cleared canonical recipient list and staged observation prerequisites into a separate active-list snapshot extension. Preserved the ordinary snapshot guard and existing actor exclusions. Native verification and all-seat list preparation remain pending.
- Verified the repaired quiet Conquest snapshot assembly on Vostro Linux x86_64 at `5efaf17`: 21 focused debug tests, all 201 locked release workspace tests, strict Clippy, formatting and release FFI pass. Original-source checks cover 73 states, 219 partial and 219 full snapshots, plus 13 delivery steps and 39 recipient reads. Active actor/list integration and server transport remain separate.

- Restored the ordinary Conquest logistics initialization call after the shared startup refactor. The native supply regressions exposed empty reserves and an absent convoy service. Initialization again runs after bases, metadata and recipient routing; disabled logistics and other modes keep their existing limits. Combined native verification is pending.

- Fixed two snapshot dependency compilation omissions: initialized the seven canonical World Match owners and supplied the recovery fixture's full-current actor-order argument. Restored the World-only refusal for unrepresented logistics startup. Existing publication callbacks and snapshot mode limits are preserved. Combined native verification is pending.

- Added a quiet snapshot admission regression for an invalid remembered-mine cell. The existing shared routing guard rejects it before terrain or fog acknowledgments change; no runtime behavior changed.

- Added an internal complete seat snapshot for explicitly admitted quiet ordinary Conquest frames. Before terrain/fog delivery, it checks actual persistent actors, paid work, recipient remembered wrecks/discovered mines and caller-owned environment events; unsupported state refuses instead of receiving empty defaults. The original recorder now checks 73 states, 219 partial projections and 219 full source snapshots, including technology omission. Combined native verification is pending; transport, spectators and active actor/list projection remain separate.

- Preserved the final verified movement snapshot repair and evidence in the separate composition dependency union. The composition descendant still needs its own combined native checks.

- Integrated the verified FieldWorks and ability/recovery provider into snapshot composition prerequisites. Preserved shared startup publication, support command dispatch and canonical movement-result tails while adding the owner's ability dispatch and cancellation component. Combined native verification remains pending.

- Added canonical ground support strikes and team fighter cover to the internal Conquest recipient cache, validated shared finish fields, and kept Assault and World snapshots refused. The original cached-source recorder now checks 72 states and 216 recipient projections, including real support command admission and mixed actor rounding. Combined native validation is pending; complete seat envelopes, active flights/shots and remaining list/work providers stay explicit boundaries.

- Integrated verified ground support and shared finish prerequisites into the separate snapshot composition branch. Preserved ability, recovery and firing initialization at the prepared publication callbacks after the shared startup refactor, keeping one publication authority. The combined branch still needs native validation; this does not enable another snapshot mode.

- Recorded the exact verified snapshot runtime head and immutable archive hash in DESIGN, replacing pending native status for the completed represented fields. Tested Rust and harness files remain unchanged.

- Verified the internal recipient snapshot and canonical movement checkpoint on Vostro Linux x86_64 at 91737e3: nine focused debug tests, all 164 release workspace tests, strict workspace/all-target Clippy, formatting and release FFI pass after clean package builds. Original source fixtures cover 70 states/210 cached projections, 13 delivery steps/39 reads and 58 command traces/259 steps. Full message envelopes, support actors and transport remain separate; three-platform Actions evidence is still required by integration.

- Fixed a strict Clippy assertion in the snapshot delivery regression by using is_empty. All focused debug and release workspace tests passed on the prior frozen head; the fresh head still needs the remaining native gates.

- Added canonical optional movement-result tails to UnitControl and the owner-only snapshot reader. Actual path failure and completion operations record their tick; later move, stop and reaction intents preserve the previous tail. Extended the original command oracle to 58 traces and 259 steps, including 518 recipient movement observations and two retained recovery/replan branches. All 246 prior steps are unchanged apart from added result/recipient observations. Cached snapshot fixtures remain 70 states and 210 recipients. Native verification is pending the managed Rust lane; no complete envelope, wire or ABI change was added.

- Added internal recipient projection of canonical capture-point contest/cut/prerequisite rows, army presets, live support cooldowns and weather values, plus current-position filtered smoke and fire rows. Reused the source-reviewed team visibility helper with an ephemeral observation index, preserving the maintained match grid. The original cached-source fixture now records 70 states and 210 recipient projections. Native verification remains queued; movement result tails, live strikes/covers and the remaining snapshot families stay explicit boundaries.

- Exposed the canonical immutable current-position team visibility predicate for support and recipient producers. Renamed the private visible-enemy-unit collector to distinguish it from point visibility; terrain/fog/range semantics and maintained grid order are unchanged. Caller validation remains required. Native point-predicate acceptance is pending.

- Extended internal ordinary Conquest recipient projections with owner plans, waiting movement orders, production queues and original paid-job identities/status. Added terrain full/delta reads and per-seat fog delivery acknowledgments over canonical observed memory and team fog, collected before the immutable cache. Original JavaScript fixtures record 56 cached states with 168 recipients and 13 delivery steps with 39 recipients. Native verification is pending the shared Rust test lane. Active engineering, aircraft, other modes and remaining snapshot families stay explicit boundaries; no complete message envelope or transport integration was added.

- Reject mismatched or zero canonical unit identities before building recipient snapshot rows.

- Applied the pinned Rust formatter to the new recipient snapshot module.

- Added an internal send-scoped Conquest projection for represented unit rows and recipient-owned economy, technology, rally, weather and finish fields. It reads canonical control, ability, recovery, firing and combat state, preserves the reference cached non-owner flag mask and hides unseen target IDs. An original-source fixture records 44 states and 132 recipient projections, including ally privacy, vehicles, cover, rounding and the distinct weapon/ability cooldowns. Missing canonical metadata returns a typed error; active air, engineering, gates and operatives remain unsupported. Plans, queued orders, terrain/fog, effects, points and the complete snapshot envelope remain pending. Native checks are pending the shared build lane.

- Stacked the checked Conquest command actuator on the reviewed recruitment and recipient-routing checkpoint, retaining its complete command behavior and canonical shared control state. Combined integration checks belong to the shared CI lane.
- Added canonical Match ground reactions, automatic retreat and idle spacing using shared command destinations, owner-known routes, firing targets and combat hit history. Three focused tests pass in debug and release, comparing 51 unchanged-source reaction/retreat cases and checking atomic rejection. Only the missing reaction timer is added to UnitControl. Air, carrier and garrison retreat exits remain explicit unsupported paths. Complete tick hookup remains separate. Adapted routing to canonical ordered-fire iteration and filled absent reserve defaults in the merged command fixture. At checkpoint ab0394d, strict Clippy stopped on two unused helpers in its inherited firing milestone. Final merged checks are pending.

- Verified the complete command/firing ancestry after recruitment metadata integration: 155 workspace tests, five focused debug/release tests, strict Clippy, formatting and release FFI build pass. The diff against the reviewed command branch contains only weapon-phase code, publication defaults, fixtures and documentation.

- Initialized canonical weapon targets and timers when Match recruitment publishes a unit, and rejects a stale firing row before payment. The existing recruitment source replay checks default rows immediately after each admitted buy; invalid staging snapshots include firing state.

- Verified the ordinary Conquest weapon/contact phase: three focused tests pass in debug and release against 114 original-source traces and 588 checkpoints, including lower-ID ties and invalid-input atomicity. All 155 workspace tests, strict Clippy, formatting and release FFI build pass. Air, rail, FPS, support, beams and active ability/terrain fire remain separate; wire, ABI and the reference pin are unchanged.
- Verified bounded Conquest ground support against 60 original-source traces and 1,400 checkpoints, including every effect/lifetime transition and unsampled-tick silence checks. Three support, three combat and three firing debug regressions pass; all 158 locked release workspace tests, strict workspace Clippy, formatting and release FFI build pass. Aircraft support and complete tick integration remain separate.

- Fixed the captured-membership prerequisite's building-wreck lifecycle call to pass explicit full-current membership. The original source wreckBuilding uses current units; captured support blast actors remain separate. This closes the first native compile failure, with the 60-trace/1,400-checkpoint source fixture unchanged. Native gates are in progress.

- Closed the support replay consumer gap on unsampled ticks: unexpected effects or premature strike/cover lifetime transitions now fail immediately. This strengthens the same 60-trace, 1,400-checkpoint source fixture without changing runtime code; native proof is pending.

- Fixed support oracle sampling that missed arrival events after repeated floating-point delay subtraction. The original-source recorder now captures every effect, strike activation/removal and cover expiry, with 60 traces and 1,400 checkpoints. Ground runtime code is unchanged from 8604e01; native verification is pending.

- Added original-source support direction-fallback cases. The ground-support recorder now covers 60 traces and 900 checkpoints. Native verification remains queued.

- Connected support to the single recorded command queue, with whole-command validation and source cooldown/manpower denials. Ground strike progression now accepts captured late actor subsets. The original-source oracle covers 54 traces and 810 checkpoints, including direct-hit exclusion, bridge failure and rubble spilling beside a fresh vehicle. A mixed Move/Support queue regression checks arrival-independent ordering, one payment and preserved movement. Native checks remain queued; aircraft support and complete tick integration remain unfinished.

- Added explicit captured actor membership for blast damage and source-list terrain casualties while keeping full canonical environment validation and ordinary projectile defaults. Bridge casualties and legacy rubble/blocked-cell checks use captured actors; garrison eviction still uses current units. Independent source review passes; native checks are queued.

- Added a bounded Conquest support actuator for paid artillery, smoke and fighter-cover calls, using canonical wallets, cooldowns, story counters and the OffMap random stream. The original-source recorder checks 36 traces and 540 admission/progression checkpoints. Native checks are queued. Aircraft support, captured-list damage membership and recorded-command integration remain pending.

- Verified the ordinary Conquest weapon/contact phase: three focused tests pass in debug and release against 114 original-source traces and 588 checkpoints, including lower-ID ties and invalid-input atomicity. All 136 workspace tests, strict Clippy, formatting and release FFI build pass. Air, rail, FPS, support, beams and active ability/terrain fire remain separate; wire, ABI and the reference pin are unchanged.

- Fixed the firing oracle retaining consumed ammo in its input record and moving a synthetic target outside the arena. The atomicity assertion compares the existing NaN pace sentinel by bits. Internal shot JSON now matches JavaScript zero serialization while retaining trajectory signs. All three focused native tests pass across 114 source traces and 588 checkpoints; release and workspace checks pass.

- Integrated the reviewed routing and executable command prerequisites for weapon-phase checks. Movement fixtures explicitly leave the newer territorial reserve fields absent. No production rule changed.

- Preflight canonical unit identities, coordinates and terrain indices before projectile iteration, so malformed later contact targets reject before earlier rounds advance.

- Expanded the firing source fixture to explicit area-weapon orders and limited/empty ammunition, covering every represented shooter kind. Rejects malformed timer and XP facts before unit firing changes. Native verification passes.

- Connected the Conquest flight driver to canonical suppression, unit/section damage and terminal terrain/blast effects, preserving contact order, launch delays and retained shooter XP. Added defined lower-ID collision ties, unsupported-mode guards and malformed-flight admission. Weapon updates now retain only scalar facts instead of cloning a unit and its route. The original-source recorder now covers 114 traces and 588 checkpoints with a 64,008-byte compressed fixture. Native differential, expiry and collision-tie checks pass.

- Exposed the canonical target setter inside the core so reaction phases keep shared volley claims consistent when intercepting rally movement.




- Connected ordinary ground and naval target acquisition, aim, cooldowns, per-model fire and physical salvo launches to Match. The Rust replay matches 66 original-source traces across 264 phases, including cover, moving fire, visibility, hold-fire, incoming threats and veterancy. Flights keep immutable launch solutions and shared volley identities. Contact stepping and damage hookup remain in progress; air, rail, operative, beam and active ability/terrain fire are explicitly unsupported by this phase.
- Verified shared finish and the explicit Assault timer/bunker phase: 17 affected debug tests and all 165 locked release workspace tests pass, along with strict workspace Clippy, formatting and release FFI. The original recorder retains 11 traces and 22 phases, with 20 represented checkpoints and two neutral-actor refusals. Full Assault ticking, server admission and three-platform CI remain pending.

- Collapsed the shared finish validation condition after strict Clippy flagged its nested form during the first native gates. Validation order and outcome are unchanged.

- Formatted the independently reviewed Assault finish and actor-rejection checkpoint with the pinned workspace formatter before its scheduled native gates. Source behavior and original fixtures are unchanged; native verification is in progress.

- Corrected Assault finish's shared sample actor guard after independent review: the hidden local-defender sentinel belongs only to World. The original controlled neutral-bunker observation is retained as unrepresented, with sampler and late-phase atomic refusal checks plus a malformed-actor regression. Ordinary commander outcomes are unchanged; no full neutral-actor parity is claimed, and native checks remain pending.

- Shared canonical finish, end reasons and typed source timeline between Conquest and explicit Assault. Assault's late phase now subtracts elapsed simulation time, prioritizes loss of all living bunkers over timer expiry, records a draw when no attacker exists, and freezes its first result and clock. Existing story callbacks and internal results use the same Match state for Assault; generic ticking and other mode actuators remain unsupported. An unchanged-source recorder covers 11 Assault traces and 22 phases; native verification is pending the scheduled build slot.

- Verified the final Assault/World/canonical Match union: 43 original-source starts and 702 units compare deployment, legacy trigger state, combat/firing defaults, control and production rows, terrain logs and structures. All 162 locked release workspace tests, focused debug regressions, strict Clippy, formatting and release FFI pass. The original five-map legacy-trigger rejection and two Clippy style errors found during checks were corrected; full Assault runtime and three-platform CI remain pending.

- Converged Assault startup with the verified World/canonical Match dependency head. Shared publication and final startup initialize existing combat/firing metadata once; recipient routing retains its Conquest guard, and Assault deployment order and filtered capture timestamps remain unchanged. Final combined verification is pending.

- Fixed an overbroad Assault admission guard found by its first native test run: five authored maps with legacy timed triggers now retain the shared scenario state. The original recorder also compares that state; newer authored scenarios remain explicitly unsupported.

- Integrated the coordinated mode-aware control initializer and World usage into Assault prerequisites. Ordinary deployment uses the shared ability-cost policy without enabling mode tick dispatch. Native combined verification remains pending.

- Brought the proven World rail annotation/inference repair and coordinated region accessors into the Assault prerequisite chain, retaining its explicit startup profile and canonical story fields. Combined native checks remain pending.

- Added an explicit Assault startup constructor and canonical defender, attacker, clock and bunker-count state. It normalizes attacker teams, cycles reserved defender spawns, drops VP-only objectives with remapped prerequisites, builds ordered trenches, sandbags, command bunkers and flak before ordinary bases, and preserves source MP and army/weather choices. A pinned original-JavaScript recorder covers 43 starts and 702 units on all 33 authored maps and six synthetic terrains. Focused debug checks, all 162 locked release workspace tests, strict Clippy, formatting and release FFI pass. Generic startup and Conquest phases still refuse Assault; Assault tick, recruitment, finish, scenarios and server delivery remain unfinished.

- Integrated the reviewed explicit World startup feature ancestry into the isolated Assault branch so both mode-specific constructors share one startup plan and publication policy. Combined native verification remains pending.

- Integrated the reviewed shared unit-publication prerequisite into the isolated Assault startup branch, preserving canonical story state and existing recruitment callers. Assault implementation and combined native verification remain pending.

- Replaced capture-only match accounting with the canonical seven source story counters, checked event callbacks and an internal Conquest result projection. Captures use the same state as death, spending/refund, built, support and plane-down callbacks. Prepared updates let recruitment publish story changes infallibly after a checked wallet commit. Seven original-JavaScript traces cover 42 actions, with source death attribution, fallen positions, signed refunds, result rounding and winner gating. Four focused story tests pass in debug and release; finish, point-income and startup tests, strict workspace Clippy and formatting also pass. Full event-site wiring and result transport remain unfinished; no damage-total statistic, dedup rule or wire/ABI field was added.

- Added the native Match Conquest victory phase and finish bookkeeping: team VP in slot order, latest still-held capture location, 0.1 m end rounding, first-winner preservation, reveal and exact Conquest timeline fields. Canonical point accounting now freezes VP and capture story counts after the winner while ownership and manpower can continue. Three focused tests compare 12 original-JavaScript traces (24 assembled-match checkpoints) and invalid-state atomicity; existing startup and point-income tests pass. Other modes, command refusal, remaining story counters, result transport and the full battle loop remain unfinished.
- Added a bounded World startup constructor with canonical home ownership, wallets, HQs, local defenders, fortifications, resource nodes, empty production and rail state, and actual initial visibility. The shared unit factory preserves source order and canonical guard controls; generator random history is retained. Five original-source records cover 2,761 units. Native checks are pending. Logistics-enabled startup, World terrain memory, mode tick phases, commands, trains and server hosting remain explicit boundaries.

- Added read-only ordinary recipient-list batch preparation and checked publication. All requested seats validate before any remembered wreck row changes; stale hull, display, mode or recipient-memory inputs reject without publication. Source replay now exercises the prepared path, with a focused late-seat failure regression written. Native verification remains pending.

- Merged the checked staged-routing provider footprint and test projection corrections into the recipient-list source successor. The provider evidence remains scoped to its recorded head; list and batch consumer native checks remain pending.

- Added an actual-source World neutral wreck row and negative-zero rounding witness to the list replay. The fixture now covers five traces and 92 actions, including the internal neutral-owner sentinel projected as source owner -1; native proof remains pending.

- Reject recipient wreck/node coordinates or wreck rotation whose source tenths rounding would overflow, before observation changes or JSON projection. Added the finite-but-unrepresentable rotation guard to the existing atomicity regression; native proof remains pending.

- Added source-backed recipient wreck, found-mine and World resource-node lists. Full wreck display facts now stay in the single recipient memory beside derived cover queries; missing imported facts reject explicitly. Mine sightings retain discovery order. Prepared ordinary and World observations check the Environment source frame, and malformed visible metadata rejects before memory/Fog updates. The original-source fixture covers five traces and 92 actions; native verification is pending.
- Verified prepared routing sight and cache transactions against 14 original births, 12 prebirth searches and one cross-team reroute. All three provider tests, focused routing and World memory debug tests, 167 release workspace tests, strict Clippy, formatting and release FFI pass. Actual recruitment wallet/story and World training integration remain separate.

- Matched JavaScript JSON number spelling for endpoint wetness values in the shared birth replay projection and removed an unused test import. The first replay otherwise matched the cold-birth view exactly.

- Corrected staged-observer cell validation and source fingerprints to use the canonical unit footprint index type. The first native compile exposed two integer-type mismatches.

- Added a fourth original World birth case with a different team’s warmed vehicle history, four accepted prebirth changes and a postbirth reroute. The recorder now covers 14 births, 12 prebirth searches and one cross-team reroute; native success/abort cache-lifetime checks remain pending.

- Kept World search histories bound to every team array moved by a successful preview, including teams not read in that transaction. Consumer source review found the selected-team-only mapping could discard other warmed incremental histories.

- Corrected the new birth replay to call the canonical byte-based World cell setter. Source recording remains unchanged; native compilation and replay are still pending.

- Checked ordered fire membership and mine ownership/discovery maps before prepared routing commits. Independent source review found these facts can change without advancing a terrain key; rejected preparations retain the original recipient and World ledgers.

- Recorded 13 original birth-sight cases: ten ordinary buys through the original command and three World produce-unit calls, plus eight warmed infantry/vehicle searches across ordered terrain changes. Added native typed-publication, abort, source-frame, cache-identity and journal-trim witnesses. Native execution and independent review remain pending.

- Restricted preview graph rebinding to the selected recipient's exact flags allocation or its matching owned vehicle-clearance arrays. Unmatched and authoritative cache identities remain untouched. Native transaction witnesses follow.

- Added routing-guard search forks that rebind existing recipient terrain identities to preview buffers while preserving prior graph versions and traversal history. Vehicle source identities follow the same mapping. Source recorder and native cache-history checks remain pending.

- Added transactional copies of derived path-search history. Copies retain external terrain identities and rebind navigation graphs to their copied vehicle buffers; aborts can discard the copy while preserving canonical warmed caches. Native cache-history protection remains pending.

- Kept ordinary route fog reads lazy when there are no fires, matching the original filter callback. A prior empty-fire read leaves first birth sight eligible to build fog; a prior fire read retains its cached mask. Original produce-unit proof is being added; native replay remains pending.

- Added borrowed staged sight sources and a recipient component preview that defers terrain acknowledgements until infallible publication. Existing fog and routing keys stay lazy; the matching World preview defers journal trimming. Original-source and native observer verification remain pending. No authoritative unit is inserted during preparation.

- Carried the reviewed local observation-index repairs into all ordinary recipient refresh, point visibility and wreck reads. These queries preserve maintained gameplay bucket order; staged-observer integration and its native regression checks follow separately.

- Kept the new validation note scoped to World recipient memory and its release FFI check; earlier generator evidence is unchanged.

- Verified owner-bound World knowledge on the merged startup head: nine core debug tests, two World memory debug tests and all 164 locked release workspace tests pass, including 120 original-source actions, journal/revision atomic guards and hidden-knowledge checks. Strict workspace Clippy, formatting and the release FFI build pass. World battle-loop, commands, full snapshots and wire integration remain unfinished.

- Merged the checked final World startup dependency into the recipient-memory branch, preserving canonical combat/firing fields, empty memory, uncontested regions and journal reset. The prior memory head passes six core tests and both 120-action debug/hidden-knowledge tests; combined release gates follow.

- Recorded the expanded four-trace World knowledge evidence: 120 actions, 27 route reads, 16 terrain deliveries, nine region reads and six wreck reads. Core atomic guards and startup checks pass; full memory replay, release and strict lint checks remain pending.

- Strengthened the World original-source recorder with an authored hidden mine during reveal and a wreck removed outside current sight, then revisited. The four traces now contain 120 actions; native replay remains pending.

- Delegated World wreck discovery and removal to the shared current-position visibility predicate, removing its private copy. World ghost removal retains its distinct source close-range rule. Native replay is pending.

- Exposed the canonical immutable current-position team visibility predicate for support and recipient producers. Renamed the private visible-enemy-unit collector to distinguish it from point visibility; terrain/fog/range semantics and maintained grid order are unchanged. Caller validation remains required. Native point-predicate acceptance is pending.

- Made the World delivery cursor branch explicit after strict Clippy rejected an unnecessary unwrap; full and incremental read ordering is unchanged. The corrected wreck oracle reproduces four traces and 119 actions.

- Fixed the World oracle's remembered-wreck iterator projection to record actual rows instead of an empty iterator object. Native replay already matched the first terrain, identity and route fingerprints; corrected wreck records are being replayed next.

- Completed the atomic guard fixture setup with the ordinary loader's required capture point. The World source recorder also retains signed-label membership maps and adds a nonmultiple-dimension region-lock trace after the startup fixture changed shape. Native checks remain in progress.

- Integrated the coordinated startup rail/station row projection and canonical region lookup into World memory. Focused atomic guard fixtures now use valid minimum map dimensions. Recipient rows populate the existing CellData fields from borrowed WorldRails, without a second rail representation. Native verification continues.

- Carried the startup lane's explicit World rail-position map type into the recipient-memory dependency tree, fixing the compiler's ambiguous index type without changing rail traversal or values. Native verification remains in progress.

- Reused the canonical checked cell-coordinate conversion for World region lookups after the first compile exposed an unavailable math helper. Imported the reviewed optional wreck-identity prerequisite from the combat lane. Native checks continue.

- Added optional durable wreck IDs to query state, preserving absent identity in older query fixtures. The authoritative wreck producer uses the dead unit ID; remembered-routing consumers can reject missing identity explicitly. No wire or C layout changed.

- Corrected World routing wetness to preserve the canonical optional weather state, using source zero wetness when absent. Independent source review caught the scalar/optional type mismatch before native checks.

- Added original-source World recipient knowledge records for three traces and 111 actions, including 6,200 accepted changes, journal and memory-log trimming, teammate delivery cursors, hidden mines, reveal, signed region IDs, remembered wrecks and per-tick route caches. The explicit World visibility phase updates canonical building ghosts and local-defender visibility. Discovered rows borrow existing rail/station metadata. Native checks and review remain pending; full World tick, snapshots and commands remain separate.

- Added checked absolute World journal cursors and prefix trimming, with an explicit zero-epoch startup reset that preserves ordinary journal drains. World runtime now owns lazy shared team terrain memory, stable accepted-row revisions, separate commander delivery and route cursors, and canonical region contested state. Native integration and original-source verification are pending.

- Fixed the missing rail track-position type annotation found by the first World native compile. Added checked World region/economy projections and optional rail/station snapshot fields with atomic post-rails row annotation after the original startup oracle found missing metadata. Mutable-terrain callers still need to invoke the explicit projection hook. Updated the crafted source case to test floating-column lookup on nonmultiple dimensions; full native acceptance remains pending.

- Added a bounded World startup constructor with canonical home ownership, wallets, HQs, local defenders, fortifications, resource nodes, empty production and rail state, and actual initial visibility. The shared unit factory preserves source order and canonical guard controls; generator random history is retained. Five original-source records cover 2,761 units and commander research initialization. Native checks are pending. Logistics-enabled startup, World terrain memory, mode tick phases, commands, trains and server hosting remain explicit boundaries.

- Reserved a fixed internal World local-defender actor identity outside commander slots. World team and alliance queries recognize that actor without adding a player seat or wallet; ordinary invalid owner behavior is unchanged. Native World construction and guarded publication remain pending.
- Verified the merged bounded World constructor with 160 locked release workspace tests, strict Clippy, formatting and release FFI. Five original startups cover 2,761 units, canonical combat/firing metadata, home ownership, visibility, terrain log order and rails; all 63 ordinary startup records remain unchanged. Parity rows stay in progress for live World and server integration.

- Formatted the new World firing metadata assertions with the pinned Rust formatter.

- Compared every World startup unit's canonical combat and firing metadata with the original source, including local defenders. Removed only duplicate notes introduced by the dependency merge; existing entries remain intact.

- Preserved reviewed canonical combat, firing, environment, routing, tick and story defaults when integrating World startup. World publication initializes combat and firing metadata for every actor; ordinary execution guards remain unchanged.

- Corrected the spawn oracle total to include the six Classic/World control cases. All source row comparisons passed; the old final count assertion expected 769 instead of 775 spawns.

- Documented the checked regional lookup and explicit post-rails snapshot projection boundaries, including the first native log failure and remaining mutable-terrain hook consumers.

- Reused the shared mode-aware control initializer for World startup and removed its private ability-cost lookup. Guard overrides stay canonical. The merged native spawn and startup checks pass.

- Fixed the missing rail track-position type annotation found by the first World native compile. Added checked World region/economy projections and optional rail/station snapshot fields with atomic post-rails row annotation after the original startup oracle found missing metadata. Mutable-terrain callers still need to invoke the explicit projection hook. Updated the crafted source case to test floating-column lookup on nonmultiple dimensions; the final merged constructor checks pass.

- Added a bounded World startup constructor with canonical home ownership, wallets, HQs, local defenders, fortifications, resource nodes, empty production and rail state, and actual initial visibility. The shared unit factory preserves source order and canonical guard controls; generator random history is retained. Five original-source records cover 2,761 units and commander research initialization. Native debug and release checks pass. Logistics-enabled startup, World terrain memory, mode tick phases, commands, trains and server hosting remain explicit boundaries.

- Connected full generator output to typed World map inputs, retaining authored landmark tags, region and cell biomes and ordered rail metadata. The generated-to-loader test compares physical terrain flags, house kinds, health and wear against original static initialization.

- Added pure World biome dressing, towns, church/factory/mine-head landmarks and ordered rail overlays after base geography. Scenery uses independent recorded-seed streams; rails draw nothing. Original source fixtures record 20 Huge/Massive cases with scenery enabled and disabled, including 741 landmarks, 1,032 stations and 1,238 lines containing 140,906 raster cells. All 20 cases and 80 dressed seed/settings replays pass the debug and release generator checks, including geography isolation, wide connectivity and home-space invariants. Match setup, visibility delivery and rail operations remain separate.
- Adapted bare World geography to the agreed landmark and region-biome input fields, supplying empty landmarks and absent biome hints for this partial generator stage.

- Connected base World geography to the agreed typed map-loader input, preserving terrain, home hints, regions, territory labels and waterway metadata. Native version 1 explicitly leaves biomes, landmark layers and rails absent.

- Added pure seeded base World geography for Huge and Massive maps: relief, rivers and tributaries, lakes and crossings, regions, roads, woods, town blocks, homes, names and weighted territories. Ten bare-geography maps match pinned JavaScript fingerprints and metadata; 80 source stress settings reproduce twice and meet wide-route connectivity, channel and home-space checks. Generation consumes one recorded Terrain-stream seed and uses core math. Biomes, landmark dressing, rails, World match setup and client delivery remain unfinished.
- Added generated World map validation and loading through the authoritative map path and typed generator handoff, with immutable ordered geography beside canonical mutable terrain. The existing oracle now has 138 cases and 58 static states, preserves 105 earlier records, and adds bare/dressed Huge/Massive worlds plus malformed region/home/layer/connectivity cases. Empty World metadata now returns Invalid, and defensive numeric/text/bounds/biome checks reject malformed source values. Ordinary Match startup refuses World maps; bounded external file loading stays in simtest. World mode startup, rail algorithms, scenarios, wire and ABI changes remain separate.

- Added typed World size, region, immutable geography and terrain inputs for the native generator-to-loader handoff. Validation and mutable World initialization follow separately; no wire or ABI interface changes. Region biome labels and explicit landmark building tags now accompany the typed handoff.
- Added the native Match Conquest victory phase and finish bookkeeping: team VP in slot order, latest still-held capture location, 0.1 m end rounding, first-winner preservation, reveal and exact Conquest timeline fields. Canonical point accounting now freezes VP and capture story counts after the winner while ownership and manpower can continue. Three focused tests compare 12 original-JavaScript traces (24 assembled-match checkpoints) and invalid-state atomicity; existing startup and point-income tests pass. Other modes, command refusal, remaining story counters, result transport and the full battle loop remain unfinished.

- Added a bounded World startup constructor with canonical home ownership, wallets, HQs, local defenders, fortifications, resource nodes, empty production and rail state, and actual initial visibility. The shared unit factory preserves source order and canonical guard controls; generator random history is retained. Five original-source records cover 2,761 units and commander research initialization. Native debug and release checks pass. Logistics-enabled startup, World terrain memory, mode tick phases, commands, trains and server hosting remain explicit boundaries.

- Connected Conquest point supply, capture and income to the assembled Match, using the tick's ordered unit list and one canonical objective/reserve state. Eight original-source traces compare 72 phases across all armies, allied and enemy teams, disconnection, supply obstruction, post-decision VP freezing and units spawned during a tick. Capture timestamps follow source winner gating; malformed input leaves objectives and wallets unchanged. This phase does not advance the clock or implement the remaining match systems.

- Added canonical objective state and standalone capture-point and point-supply phases. Four focused tests compare 214 original-JavaScript capture traces (1,165 checkpoints) and 223 supply states, including exact capture progress, event order and control/reached masks. Preserved allied ownership, sequential prerequisites, forced-reserve guards, circular safe zones, MOVE-only supply seeds and square point-connectivity checks. Inputs are validated before objective mutation. Match scheduling, story application, income, refill networks and win/loss integration remain unfinished; no ABI or wire interface changed.
- Added shared mode-aware UnitControl initialization using compiled ability costs, and selected it from the staged factory's actual Game mode. The original spawn oracle preserves all 55 earlier scenarios and adds six Classic/World spawns for absent, paid and free abilities. This source-only prerequisite still awaits native verification; World startup can remove its private cost lookup.
- Reserved a fixed internal World local-defender actor identity outside commander slots. World team and alliance queries recognize that actor without adding a player seat or wallet; ordinary invalid owner behavior is unchanged. The explicit World constructor and guarded publication are now verified within their bounded startup scope.

- Added shared mode-aware UnitControl initialization using compiled ability costs, and selected it from the staged factory's actual Game mode. The original spawn oracle preserves all 55 earlier scenarios and adds six Classic/World spawns for absent, paid and free abilities. The merged native checks verify all 775 spawn rows; World startup uses this shared initializer.

- Preserved canonical recruited combat defaults through the shared publication callback when integrating the reviewed combat ancestry. Fresh combat identities reject before payment; production stepping remains under implementation.
- Added shared mode-aware UnitControl initialization using compiled ability costs, and selected it from the staged factory's actual Game mode. The original spawn oracle preserves all 55 earlier scenarios and adds six Classic/World spawns for absent, paid and free abilities. This source-only prerequisite still awaits native verification; World startup can remove its private cost lookup.

- Preserved canonical recruited combat defaults through the shared publication callback when integrating the reviewed combat ancestry. Fresh combat identities reject before payment; production stepping remains under implementation.
- Added canonical objective state and standalone capture-point and point-supply phases. Four focused tests compare 214 original-JavaScript capture traces (1,165 checkpoints) and 223 supply states, including exact capture progress, event order and control/reached masks. Preserved allied ownership, sequential prerequisites, forced-reserve guards, circular safe zones, MOVE-only supply seeds and square point-connectivity checks. Inputs are validated before objective mutation. Match scheduling, story application, income, refill networks and win/loss integration remain unfinished; no ABI or wire interface changed.

- Verified shared unit publication with 130 workspace tests, five release transaction/recruitment tests, strict Clippy/formatting and independent review. Original JavaScript regeneration matches six traces and 33 buys, including the negative-HP casualty regression; World/FPS execution and training remain separate integrations.

- Staged the source-reviewed ground Support admission and shared command variant in recorded input integration. Its actuator source fixture is verified; exact combined native proof remains pending.

- Kept the full remembered-wreck getter on a local observation index too, preserving gameplay bucket order when snapshots read wreck memory between simulation phases.

- Combined FPS identities with the checked Match state and kept the newer remembered-routing fast path. Observation and wreck discovery use a fresh local spatial index so command reads retain gameplay bucket order. Exact combined native checks remain pending.

- Combined the prepared unit-publication transaction with canonical combat and firing initialization, retaining both stale-metadata checks before recruitment charges. Recorded gameplay input integration consumes this shared factory.
- Routed the Match engineering fixture consumer through typed command parsing and dispatch, so its pending native proof also requires the coordinated Dig admission and synchronous cancellation hooks.

- Extended the Match digging recorder to 12 traces and 47 actions using actual path requests, FIFO deferral, synchronous Stop cancellation and failed-route job dropping. Native execution still awaits the input and routing dependency.

- Added a staged Match ordinary-dig actuator using the canonical wallet, terrain and field-work job owner, with real sight checks, garrison exit, synchronous activity projection and story counters. Eight original-source traces cover 31 admission and lifecycle actions. Native proof, typed Dig dispatch and live tick binding remain pending.

- Reserved shared command denial names for source manpower, maximum, missing-builder and visibility refusals, allowing the separate ordinary-dig actuator to use the single dispatcher enum. No gameplay handler or queue changes are included; native actuator proof remains pending.

- Preserved recruited combat metadata in the shared publication callback and rejected occupied combat IDs before charging during integration.
- Verified the bounded Conquest ability/recovery provider at exact runtime/test head `1f9a16b`: 13 core debug checks (four ability, two recovery), three firing and two recruitment debug checks, all 177 locked release workspace tests, strict Clippy, formatting and release FFI. Independent source and debug/release replay checks pass. Added phase API documentation and kept full tick/engineering/other-mode/ABI/transport parity in progress; final evidence commits preserve Rust/harness trees.

- Resolved strict Clippy findings in the native recovery validation and replay helpers without changing their behavior. The release workspace suite passed 177 tests before this cleanup; exact final checks are rerunning.

- Preserved Blocked precedence for a typed nonfinite aimed point before unsupported-project checks. The existing project-boundary replay now verifies that invalid aim preserves work activity, while valid replacement still refuses unrepresented projects.

- Corrected replay setup to represent visibility membership as sorted unique IDs while preserving the original actor/grid insertion order for tie cases. This satisfies canonical routing validation without changing target membership. Native comparisons are rerunning.

- Fixed the first native ability differential: ineligible or missing selected IDs retain their position in per-unit refusal order, so a trailing missing ID returns Needs when no prior unit succeeded. Resource/control preflight still uses only eligible units. Native checks are rerunning.

- Fixed the first native compiler findings: authoritative repair preflight now requires the canonical optional maximum HP before arithmetic, and the test snapshot builds control data separately within the JSON macro limit, and replay controls use the actual bounded command constructor. Native checks are rerunning.

- Consumed the typed-flight source convergence repair while preserving the canonical buff/AP borrow. Direct launch lifetime uses the same explicit unbounded-flight formula, and source inputs preserve zero-valued hit attribution. Final combined native proof remains pending.

- Extended the original recruitment replay to verify ability and recovery defaults at the shared publication boundary, preserving same-batch buy-to-ability admission. Combined native execution remains pending.

- Connected canonical ability buff and AP state to committed ordinary weapon launches: suppressive fire uses half damage, 2.5 times suppression and half the firing interval; qualifying AP uses perfect launch accuracy and is spent after successful launch preflight. Salvos keep their existing path. Five original-source firing cases and native consumers cover the payload, AP retention and no-ammo behavior; native execution remains pending.

- Merged the byte-identical typed-flight convergence and checked publication prerequisite, retaining ability/recovery defaults inside the infallible recruitment publication callback. The combined ability proof remains pending.

- Rejected smoke allocator collisions with current live units before any selected-unit effect, extending the existing mixed-selection identity regression. Native proof remains pending.

- Connected manual aimed replacement to real paid field-work cancellation without a refund, and rejected unrepresented build or mass-entrench projects before control writes. The original ability recorder now has 36 traces (157 actions), with a separate unsupported-project boundary and a written cancellation regression. Native proof remains pending.

- Added one shared field-work cancellation helper for staged transactions borrowing wallet/story and unit state separately. Match delegates to the same implementation, including identity and activity checks before mutation. Native checks remain pending.

- Added the approved canonical Match field-work owner and startup default, plus synchronous cancellation that removes a real descriptor before clearing its activity flag without a refund. Missing or inconsistent activity rejects before writes. Component and combined native proof remain pending.

- Integrated the frozen field-work component as a source-only prerequisite for the approved canonical Match job owner. Its source recorder and review are recorded, while queued native proof remains pending.

- Updated the provision prerequisite to its verified supply checkpoint (137 release workspace tests, 14 affected debug checks and strict Clippy/formatting). Its runtime source is unchanged; the combined ability/recovery proof remains pending.

- Bound component replay recipients to their actual replacement World snapshot instead of stale startup memory. Kept fixture setup inside test-only core modules so resetting observation state adds no public restore API. Native checks remain pending.

- Extended the native ability replay to 33 Conquest cases (147 actions), including actual ordinary-fire buff/AP payloads, plus two paid-mode refusals. Added unchanged-state checks for smoke ID collisions in mixed selections and exhausted medic path identity. Native execution remains pending.

- Added original-source ordinary-fire cases for suppressive buffs and AP consumption, including naval target restrictions, manual AP against concrete and empty-ammo retention. The ability recorder now contains 35 traces and 156 actions; the canonical firing borrow and native proof remain pending.

- Integrated stable source-only provision and typed-flight prerequisites for the ability/recovery compiler pass. Reconstructed an erroneous local conflict resolution from preserved Git blobs before any build; final dependency and combined native proofs remain pending.

- Added native fixture consumers for 28 Conquest ability traces (132 actions), two explicit paid-mode refusals and all 23 recovery traces (133 actions), including canonical cache-first provisions. Consumers are source-written and formatted; they have not yet run against incoming runtime prerequisites.

- Fixed recovery recorder input aliasing: source provision spending now mutates cloned stock, preserving the recorded cache action's five provisions for independent native replay. Output snapshots retain the actual source mutations.

- Used a canonical cache identity in the recovery stock fixture, retaining the original cache-first provision behavior so its native consumer can use the real convoy state. Native replay remains pending.

- Matched recovery aid-owner validation to the canonical unsigned owner type, preserving out-of-range rejection without an impossible negative-owner branch. Native checks remain pending.

- Marked the bounded Conquest ability, healing and mine-detection parity rows in progress, with source-only evidence and explicit pending native checks. Paid modes, full tick integration and field construction remain separate.

- Extended recruitment identity admission to reject stale combat, ability and recovery rows before charging or publishing a new unit. This preserves default metadata for a buy followed by an ability in the same recorded-input batch. Native combined verification remains pending.

- Wrote the aimed ground-ability phase against the shared physical-flight and salvo producers, including current-ammo rechecks, automatic route retention and budgeted walks. Smoke admission rejects IDs already held by a smoke cloud or wreck before changing selected units. Fixed cadence healing to use ten ticks of elapsed time and added original-source proof (23 recovery traces, 133 actions). Incoming flight/provision dependencies and native differential checks remain pending.

- Added immediate canonical medic route replacement and captured-frame reinforcement with actual provision hooks and spending tallies. Corrected the recovery recorder to capture separate frames on cadence ticks 9 and 10 (23 traces, 133 actions). Native differential verification and aimed-flight execution remain pending.

- Wrote typed Conquest Ability/Autocast dispatch, canonical instant abilities, all ground autocast judgments and the existing FIFO aimed-path binding. Ability cooldown/buff timers remain separate from weapon timers; smoke IDs use the shared unit counter. The ability recorder now pairs the canonical Combat purpose stream at seed 701. Aimed launches, reinforcement and native differential consumers remain unfinished; no passing native execution claim is made.
- Reject zero, future and mismatched live operative unit identities before tick mutation, including the zero ID reserved for a dead companion. Historical metadata-backed controls keep their existing nonzero allocator bounds. The source guard follow-up is separate from the frozen provider; native admission regression is pending.

- Strengthened operative preflight to inspect every operative control row, rejecting unbacked or future identities while preserving metadata-backed dead rows retained for projectiles. Added original full-step recordings: 15 traces, 576 operations and 506 source ticks, with 10 seeded Combat draws and exact paid/led-squad respawn checks. Native replay and tick consumption remain pending.

- Added a source-written operative turn provider for the sole Match tick runner: registry and next-clock preflight, one movement/timer turn, then immediate canonical fire or grenade request consumption. Tick placement, death/respawn consumer hooks, full-step fixtures and native verification are pending; no second timer or runtime state was added.

- Verified combined first-person ray, damage and typed grenade phase methods: 20 focused debug tests, all 174 locked release workspace tests, strict Clippy, formatting and release FFI build pass. Independent copied binaries pass 15 tests in each profile; original recorders pass 49 effects traces/66 operations and 17 lifecycle traces/536 operations. Both ordinary aliases are covered; tick dispatch, grenade settlement and client acceptance remain pending.

- Ordered the added companion modules consistently with the core formatter. Module contents and public interfaces are unchanged.

- Removed a duplicated smoke lifetime field from the inherited routing replay fixture so the complete release workspace test build compiles. Its smoke state is unchanged.

- Fixed two remembered-wreck observation sites that sorted the live gameplay grid during squad-follow routing. They now use a separate current-position index, preserving the recorded maintained bucket order and the same visibility facts.

- Raised the FPS replay test's macro recursion limit so its complete represented-unit JSON comparison compiles. The recorded data and runtime rules are unchanged.

- Fixed the direct building-wreck caller after captured blast membership added an actor-order argument. Building retirement keeps its source fresh current-unit membership for each section; captured blast behavior is unchanged.

- Fixed the shared alias rejection test to snapshot canonical command rows rather than require Clone and PartialEq on the command dispatcher. Guard ordering and whole represented actor-state checks are unchanged.

- Added the ordinary Default alias to FPS grenade admission through the shared firing guard and aligned fire admission with internal mode consistency. Rewrote the earlier artificial Default-refusal regression: both aliases replay the same source shots and 11 grenade launches/77 samples, while World and inconsistent internal mode state refuse without changing counters, flights, events or randomness. The dependency and combined FPS changes are source reviewed; native checks remain pending.

- Integrated the checked typed ability-flight dependency into the FPS grenade follow-up, retaining canonical generic hurt and the separate observation grid. The combined FPS fire/grenade tree still awaits its own native checks.

- Prepared ordinary-Conquest companion grenade publication through the shared typed flight primitive, with source range clamping, duration before map-edge clipping and grenade counters committed after launch. Replay checks cover nine source traces, 11 launches and 77 trajectory samples, plus atomic rejection cases. Dependency integration and native checks were pending at this source checkpoint; the default-alias follow-up is recorded above.

- Added source-written infantry body geometry, sampled first-person ray preparation and canonical seeded shot publication using generic hurt and existing small-arms fields. The original recorder checks 49 traces, 39 squad geometry cases and 66 operations, including carried-target contact coordinates. Native compilation/replay and typed grenade actuation remain pending; no network or C interface changed.

- Extracted canonical single-target generic hurt for FPS and other direct effects, retaining source damage reductions and rider disembarkation without projectile armor, shooter XP or radial impulse. Hurt records keep the contact position before rider movement; explosions add radial impulse afterward. The shared source diff is independently reviewed; native regression verification is pending.
- Added a typed internal small-arms shot event for the operative producer, preserving its existing effect, shooter, endpoint and optional enemy/man fields. No contact or hit-direction fields were added.

- Preflighted canonical shooter metadata and finite ammunition before ability/salvo launches, and reject malformed retained blast identities before stepping any flight. Timer input bounds keep physical grenade pruning safe.

- Integrated the checked ordinary firing and combat ancestry into the FPS effects lane, retaining shared batch publication and initializing canonical firing/combat metadata in its callback. Recipient observation retains its separate index. Native validation of this combined follow-up is pending.
- Added explicit captured actor membership for blast damage and source-list terrain casualties while keeping full canonical environment validation and ordinary projectile defaults. Bridge casualties and legacy rubble/blocked-cell checks use captured actors; garrison eviction still uses current units. Independent source review passes; native checks are queued.

- Added a bounded Conquest support actuator for paid artillery, smoke and fighter-cover calls, using canonical wallets, cooldowns, story counters and the OffMap random stream. The original-source recorder checks 36 traces and 540 admission/progression checkpoints. Native checks are queued. Aircraft support, captured-list damage membership and recorded-command integration remain pending.

- Added internal first-person companion entry, validated input and press counters, deterministic movement/collision, loadout timers, ordinary-command squad following, death hooks and atomic source-ordered respawn batches. Five FPS tests pass in debug and release against 17 original JavaScript traces with 536 operations, exact float bits and maintained-grid queries; two recruitment and two startup tests also pass. Strict workspace Clippy and formatting pass. The replay caught routing observation sorting the gameplay grid during squad commands; observation now uses a separate current-position index. Fixed the stacked dependency's duplicate firing field and stale fixture defaults, and gave the source fixture a valid capture point. Fire rays, damage, grenade effects, full match scheduling, server/client integration and the pending hit-direction privacy proposal remain separate; no C or network interface changed.

- Fixed publication validation rejecting unrelated casualties with negative HP before source death removal. Existing units accept finite negative health, while new drafts and staged squad HP stay nonnegative. An added original-source buy trace protects the admission behavior.
- Admit Default as the ordinary Conquest alias for targeting, firing and typed ability launches, requiring consistent Game.mode state. Rewrote the existing source replay tests to exercise both aliases and expanded atomic rejection checks for actual other modes; the separate FPS owner will replace its artificial Default-rejection test after consuming this helper. Native follow-up checks are pending.

- Reserved a fixed internal World local-defender actor identity outside commander slots. World team and alliance queries recognize that actor without adding a player seat or wallet; ordinary invalid owner behavior is unchanged. Native World construction and guard tick execution remain pending.
- Verified typed ability flights on compiled head e1e74ad: five focused debug/release tests, all 162 locked workspace release tests, strict Clippy, formatting and release FFI build pass. The source oracles reproduce 30 ability-flight traces with 210 checkpoints and 114 ordinary firing traces with 588 checkpoints. Conquest-only launch admission and caller-owned ability/FPS state remain explicit.

- Removed a literal-None lifetime fallback left after ordinary salvos moved into the shared launcher, preserving the existing direct-round expiry calculation and satisfying strict Clippy.

- Added the native Match Conquest victory phase and finish bookkeeping: team VP in slot order, latest still-held capture location, 0.1 m end rounding, first-winner preservation, reveal and exact Conquest timeline fields. Canonical point accounting now freezes VP and capture story counts after the winner while ownership and manpower can continue. Three focused tests compare 12 original-JavaScript traces (24 assembled-match checkpoints) and invalid-state atomicity; existing startup and point-income tests pass. Other modes, command refusal, remaining story counters, result transport and the full battle loop remain unfinished.
- Fixed the ability-flight oracle input recording to retain the source zero incoming-shooter sentinel, and made replay comparison errors name the mismatched field. No launch rule changed.

- Integrated the checked shared-publication firing base into typed ability-flight work, preserving both combat/firing fresh-ID guards and publication defaults. Typed launch behavior and fixtures are unchanged; the combined code is verified by the checks recorded above.

- Kept satchel oracle targets within each ability's actual range and corrected the design description of Commando satchels. Launcher admission remains the caller's responsibility.
- Reserved a fixed internal World local-defender actor identity outside commander slots. World team and alliance queries recognize that actor without adding a player seat or wallet; ordinary invalid owner behavior is unchanged. Native World construction and guard tick execution remain pending.

- Removed the obsolete local weapon-blast import after flights began retaining their own typed blast source.





- Fixed physical ability launch admission at the inclusive map edge, which the source ability command permits. Added an unchanged-source grenade edge case.

- Added typed grenade/satchel launch requests, retained ability blast profiles in canonical flights, and shared the physical salvo launcher with ordinary fire and barrage. Flight-linked grenade tickets keep source late-phase pruning without a second blast. The new pinned-source oracle records 30 traces and 210 checkpoints; the native replay and launch guards pass the checks recorded above.
- Refreshed the consolidated server delta, list, backpressure and timing frontier in PR #137 onto ABI 2 main `13a8d1f`. Preserved both changelog histories and all server source, original-source recorders and fixtures. Only additive changelog entries conflicted; fresh combined-head platform checks remain pending.

- Added host tick catch-up with the source's four-tick cap and backlog drop, plus snapshot cadence from rolling timing percentiles. Snapshot phases are recorded only on scheduled snapshot ticks; sustained spare capacity recovers the interval. Timing inputs and counter capacity are checked before mutation. The original-source recorder covers 8 meter traces with 747 samples and 7 clock traces with 34 polls. The combined server checkpoint passes 23 debug tests, 173 release workspace tests, strict Clippy, formatting and release FFI at 315f46a. Actual room-loop wiring remains pending; AI keeps its recorded schedule.

- Integrated the server delta, list and socket backpressure checkpoints with the reviewed core ancestry. All original server tests and source fixtures are retained; final native checks remain pending.

- Added socket-local snapshot backpressure with the source's 256 × 1024 UTF-16-unit limit, one owed catch-up frame and stale-socket callback isolation. Write tickets reject duplicate completion and capacity errors before changing counters. Watcher sockets above 4 MiB receive the original 1013 close decision. The original-source recorder matches 13 traces, 54 callback steps and 12 watcher cases through both mode branches. Native checks and room transport wiring remain pending.

- Added ordinary-room shared wreck/node list versions and World recipient-local list history, composed with the unit delta ledger. Full resync and reconnect reset include lists; invalid frames retain delivery state. List equality compares JSON content without depending on object key order or integer/float spelling, and checked version updates cannot partially overflow. The original-source recorder matches 7 traces and 75 steps, including removal of stale delta flags. Native checks and room snapshot wiring remain pending.

- Added recipient-local unit delta ledgers for changed rows, ordered removals, held fingerprints, full resync and start/reconnect resets. The original source oracle matches 68 traces and 409 frames, including actual recipient snapshots from all 33 authored maps. The ledger accepts already filtered rows and rejects malformed or duplicate rows before changing state. Independent source review is clear; native checks, snapshot production and room simulation remain pending.

- Embedded all 33 original authored maps (1,349,980 JSON bytes) in a separate private server catalogue and added native match construction without Node, filesystem map reads or a reference checkout. Cached validated maps remain immutable; each match gets independent mutable world state. Original mines, materials and triggers are retained. Public map routes still use their filtered assets and refuse editor credential access to private data. Room simulation and generated World startup remain unfinished.
- Allow 40 minutes for the full three-platform Rust CI job. The combined snapshot frontier reached World-memory tests with no assertion failures before its previous 20-minute limit cancelled all three jobs. Formatting, strict Clippy, the complete debug suite, release FFI build and Linux C replay remain required.

- Refreshed the consolidated Rust frontier in PR #119 onto merged ABI 2 main `d88ef6d`. Preserved all core behavior, both changelog histories, the six approved recipient-view calls and the exact header. Only additive changelog entries conflicted; combined-tree platform checks are rerun on the refreshed head.

- Added canonical Match ground reactions, automatic retreat and idle spacing using shared command destinations, owner-known routes, firing targets and combat hit history. Three focused tests pass in debug and release, comparing 51 unchanged-source reaction/retreat cases and checking atomic rejection. Only the missing reaction timer is added to UnitControl. Air, carrier and garrison retreat exits remain explicit unsupported paths. Complete tick hookup remains separate. Adapted routing to canonical ordered-fire iteration and filled absent reserve defaults in the merged command fixture. At checkpoint ab0394d, strict Clippy stopped on two unused helpers in its inherited firing milestone. Final merged checks are pending.
- Preserved both combat and firing defaults in the shared recruitment publication callback, including fresh-ID guards before charging.
- Added typed grenade/satchel launch requests, retained ability blast profiles in canonical flights, and shared the physical salvo launcher with ordinary fire and barrage. Flight-linked grenade tickets keep source late-phase pruning without a second blast. The new pinned-source oracle records 30 traces and 210 checkpoints; native verification is pending the shared build slot.

- Verified the complete command/firing ancestry after recruitment metadata integration: 155 workspace tests, five focused debug/release tests, strict Clippy, formatting and release FFI build pass. The diff against the reviewed command branch contains only weapon-phase code, publication defaults, fixtures and documentation.

- Initialized canonical weapon targets and timers when Match recruitment publishes a unit, and rejects a stale firing row before payment. The existing recruitment source replay checks default rows immediately after each admitted buy; invalid staging snapshots include firing state.
- Verified the bounded on-map aviation component on Vostro Linux x86_64 at code head d159ca0: nine focused debug tests, all 174 release workspace tests, strict workspace/all-target Clippy, formatting and release FFI build pass after both profile cleans. Native replay matches all 18 aircraft constructors and 42 traces with 3,410 checkpoints. The proof required two test-literal fixes and two equivalent supply-test wallet-copy fixes, with no runtime or fixture changes. Recorded-command, aircraft retirement and sole tick integration are separate native-pending continuations; automatic, ground-target and area aircraft weapons remain unsupported.

- Verified the crater arithmetic repair together with the checked aircraft context on Mac Apple Silicon at code 76c817d. The original oracle passes 48 environment traces and 261 actions; mandatory environment/terrain tests pass all five cases in debug and release, including former Int8 overflow and extreme slopes. Independent copied binaries pass five tests in each profile. All 184 release workspace tests, strict workspace/all-target Clippy, formatting and release FFI build pass. No source repair was needed during this proof, and the retained aircraft hooks remain separate from production tick integration.

- Verified the coherent aircraft provider, recorded commands, firing context, retirement and tick hooks on Mac Apple Silicon at code d0e54d1: all 19 focused debug tests, all 184 release workspace tests, strict workspace/all-target Clippy, formatting and release FFI build pass. Independent copied binaries pass all 19 debug tests. The owned phase consumer matches 10 original full-step traces, 4,972 steps and 9,965 aircraft/AA calls. Fixed a replay-only negative-HP publication error by applying incoming corpse HP after valid birth; production runtime and expected fixtures are unchanged. Sole Match tick consumption and automatic, ground-target or area aircraft weapons remain unfinished.

- Fixed the aircraft retirement replay's negative-HP scene construction after its first native failure. The consumer now publishes a valid fresh unit and then applies incoming corpse HP, matching the original spawn-then-patch sequence. The production publication guard and retirement fixture are unchanged; renewed coherent aircraft native gates remain pending.

- Added aircraft phase hooks for the sole Match tick owner, pure next-clock turn/AA/retirement admission and shared AA prepare/apply arithmetic. The original full-step recorder captures 10 traces, 4,972 steps and 9,965 aircraft/AA calls; an unobserved replay agrees after every step. It retains complete source unit, player, event and projectile witnesses and verifies that aircraft skip ordinary suppression and general timers. Native phase consumers replay held commands on the existing queue and compare every owned phase without copying aircraft or AA results. Native execution and the sole tick owner's integration are pending; automatic, ground-target and area aircraft weapons remain explicit unsupported phases.

- Admitted owned aircraft as ordinary firing context at their source off-map bases and during entry or return. Aircraft require canonical sortie, combat, firing and control metadata; ordinary actors keep their map bounds. Prior-pose capture now validates context before writing. The original whole-step recorder covers 12 aircraft cases and 24 before/after contexts with no generic flights or shots. Added focused context and atomic-refusal tests; native checks and tick integration remain pending.

- Added the mixed aircraft and dead tank regression for the shared terrain admission repair. Four malformed terrain cases now protect the clock, actors, wallets, metadata, World, environment seed and next ID before either prospective admission or retirement can write. Original retirement regeneration still checks seven cases; native execution is pending.

- Widened crater height and neighbor-slope subtraction before storing terrain, fixing Int8 overflow at minimum height and extreme neighboring levels. Four unchanged-source traces cover both overflow paths and ordinary upper-level digging; all 44 existing traces remain unchanged. Source replay now checks 48 traces and 261 actions. Native regression execution remains queued.

- Reject malformed live terrain shapes in shared environment admission before retirement removes actors or debris changes terrain. Present optional arrays must match the grid; flat height remains supported. Added a focused rejection test covering 21 shape failures and absent optional layers. Source review and formatting are checked; native execution is pending.

- Prepared ordinary retirement for registered aircraft and sparse ground AA metadata, replacing the blanket aircraft refusal that also rejected living actors. Added a read-only prospective-clock admission using the real aviation registry and copied environment seed/ID values. Dead aircraft create no hull, preserve queued AA events and retain Combat/Firing source rows; the existing death-story consumer remains singular. Seven original retirement cases include finite off-map Base aircraft and a real AA kill followed by one bounty/death tally. Two focused native tests are written; execution remains pending. No tick or interface changes.

- Restored the source's forced-unit stance exclusion after independent command review caught an overbroad eligibility arm. The source names legacy command alternatives, while actual stance commands use t=stance and remain excluded. Added the real forced-ground stance regression; the command oracle now passes 71 traces and 147 checkpoints. Native command proof remains pending.

- Connected bounded aircraft Move/Attack/Stop/Escort/Retreat and hold-fire controls to the existing recorded command dispatcher. Prepared aircraft selections validate before convoy, supply or control writes; aircraft branches bypass ground routes and recipient Fog reads. The unchanged source command oracle records 70 traces and 145 checkpoints, with distinct cleanup, clamping, target denials and mixed selection behavior. Queued aircraft, automatic/ground weapons and ground branches of the new variants remain explicit unsupported phases. Source/native queue and atomicity consumers are added; native proof remains pending.

- Replaced two inherited supply-test wallet copies with equivalent to_vec calls after Vostro's strict Clippy rejected the iterator spelling. Runtime and fixtures are unchanged. The prior aviation checkpoint passed nine debug tests and every release workspace test; renewed Clippy, formatting and FFI gates remain pending.

- Fixed two aircraft AA test duration literals rejected by the first Vostro compilation. They now use Rust's required 0.05 spelling. Runtime and source fixtures are unchanged; no native tests ran before that compiler failure, and the renewed native proof remains pending.

- Consumed the independently reviewed building-wreck lifecycle compile repair: this caller explicitly passes full-current membership, as the original source does. Ground support gates passed on the provider; this aviation/command continuation still awaits its own native proof.

- Fixed the pending aviation consumer's raw JSON number comparison: integral source numbers and Rust floating representations now compare exact f64 bits, with only JSON zero normalization. Canonical state bit strings remain exact. Runtime and the 18-constructor/42-trace/3,410-checkpoint fixture are unchanged; native proof remains pending.

- Added a bounded on-map aviation actuator with canonical staged aircraft publication, held patrol/escort and fighter air-target missions, flight/orbit/home/rearm transitions, and continuous AA over captured shooters and fresh grid targets. The unchanged prototype oracle records 18 constructors, 42 traces and 3,410 checkpoints, including exact grid-order ties and every effect call. Independent review fixed a killed fighter firing later in the same AA phase. Native validation, automatic/ground aircraft weapons, retirement and tick/recorded-command integration remain pending.

- Added an explicit staged aircraft spawn path while retaining ordinary UnsupportedAir admission. Shared unit defaults and scatter are factored once; aircraft still scatter before their authoritative air-base override and start parked with auto-retreat off. The unchanged source oracle records 18 aircraft constructors. Native validation and actual sortie/AA runtime remain pending.

- Added actual paratrooper admission and delivery through current-position visibility, pending population and shared prepared unit publication, with canonical reserves/combat/firing metadata. All eight off-map support kinds now have source actuators. The source oracle passes 268 traces and 5,922 checkpoints, including multi-flak ammunition/forced-stranded states and carrier/rider strafing order. Fixed the ordinary Conquest Default mode alias. Native differential verification and complete tick hookup are pending; continuous anti-air against on-map aircraft remains an explicit unsupported sortie prerequisite.

- Strengthened aircraft oracle sampling to capture actual arrival, payload, interception and removal events, continuing through recon and fighter-cover expiry. The source recorder passes 188 traces and 4,212 checkpoints. Native proof remains pending.
- Exposed the canonical immutable current-position team visibility predicate for support and recipient producers. Renamed the private visible-enemy-unit collector to distinguish it from point visibility; terrain/fog/range semantics and maintained grid order are unchanged. Caller validation remains required. Native point-predicate acceptance is pending.


- Integrated the source-stable canonical reserve preparation prerequisite for paratrooper publication. The aircraft continuation and this combined ancestry remain native-pending; existing ground proof remains frozen separately.

- Added source-work aircraft payloads for recon, strafing, bombing and dive strikes through canonical combat, flak ammunition and crater mutation. The unchanged prototype oracle passes 188 traces and 2,820 checkpoints, including interception and actual visibility readbacks. Native differential checks, paratrooper publication and complete tick hookup remain pending.

- Integrated the immutable prepared-publication prerequisite into the separate aircraft support continuation. Ground support verification remains on its unchanged frozen candidate; this combined continuation has no native proof yet.

- Started the aircraft support continuation with one canonical Game strike geometry and runtime timer owner, exact pending-drop metadata and source-order recon interception. Payload expansion and original-source/native proof are in progress; the verified-source ground checkpoint stays frozen separately.

- Extracted canonical single-target generic hurt for FPS and other direct effects, retaining source damage reductions and rider disembarkation without projectile armor, shooter XP or radial impulse. Hurt records keep the contact position before rider movement; explosions add radial impulse afterward. The shared source diff is independently reviewed; native regression verification is pending.
- Added canonical ordinary-Conquest ground supply, real safe convoy routes and physical handoff. Native comparisons pass for 233 networks, 39,839 refill rates, 324 handoffs, 63 logistics constructors with 663 reserve records, and three original-hook runtime traces (873 phases, 72 checkpoints). Final route metadata and cache repairs are awaiting the next native check. Independent review fixed route-clear identity changes, invalid initialization publication, lazy recipient reads and ordered danger-view updates. The 468-route source fixture alternates ordinary and danger searches; those searches now retain separate graph caches. Immediate route searches publish endpoint and failure-reset effects, while queued projected searches leave live metadata intact. Timestamp and retry fixtures compare float bits, and merged command/routing fixtures include current reserve and smoke fields. Actual runtime traces include Move, two waiting destinations, Stop, Resume, support spending and three convoy deaths. Forced withdrawal, World supply and the complete tick remain separate.

- Added original-source support direction-fallback cases. The ground-support recorder now covers 60 traces and 900 checkpoints. Native verification remains queued.

- Connected support to the single recorded command queue, with whole-command validation and source cooldown/manpower denials. Ground strike progression now accepts captured late actor subsets. The original-source oracle covers 54 traces and 810 checkpoints, including direct-hit exclusion, bridge failure and rubble spilling beside a fresh vehicle. A mixed Move/Support queue regression checks arrival-independent ordering, one payment and preserved movement. Native checks remain queued; aircraft support and complete tick integration remain unfinished.

- Added explicit captured actor membership for blast damage and source-list terrain casualties while keeping full canonical environment validation and ordinary projectile defaults. Bridge casualties and legacy rubble/blocked-cell checks use captured actors; garrison eviction still uses current units. Independent source review passes; native checks are queued.

- Added a bounded Conquest support actuator for paid artillery, smoke and fighter-cover calls, using canonical wallets, cooldowns, story counters and the OffMap random stream. The original-source recorder checks 36 traces and 540 admission/progression checkpoints. Native checks are queued. Aircraft support, captured-list damage membership and recorded-command integration remain pending.

- Verified the ordinary Conquest weapon/contact phase: three focused tests pass in debug and release against 114 original-source traces and 588 checkpoints, including lower-ID ties and invalid-input atomicity. All 155 workspace tests, strict Clippy, formatting and release FFI build pass. Air, rail, FPS, support, beams and active ability/terrain fire remain separate; wire, ABI and the reference pin are unchanged.

- Fixed the firing oracle retaining consumed ammo in its input record and moving a synthetic target outside the arena. The atomicity assertion compares the existing NaN pace sentinel by bits. Internal shot JSON now matches JavaScript zero serialization while retaining trajectory signs. All three focused native tests pass across 114 source traces and 588 checkpoints; release and workspace checks pass.

- Integrated the reviewed routing and executable command prerequisites for weapon-phase checks. Movement fixtures explicitly leave the newer territorial reserve fields absent. No production rule changed.

- Preflight canonical unit identities, coordinates and terrain indices before projectile iteration, so malformed later contact targets reject before earlier rounds advance.

- Expanded the firing source fixture to explicit area-weapon orders and limited/empty ammunition, covering every represented shooter kind. Rejects malformed timer and XP facts before unit firing changes. Native verification passes.

- Connected the Conquest flight driver to canonical suppression, unit/section damage and terminal terrain/blast effects, preserving contact order, launch delays and retained shooter XP. Added defined lower-ID collision ties, unsupported-mode guards and malformed-flight admission. Weapon updates now retain only scalar facts instead of cloning a unit and its route. The original-source recorder now covers 114 traces and 588 checkpoints with a 64,008-byte compressed fixture. Native differential, expiry and collision-tie checks pass.

- Exposed the canonical target setter inside the core so reaction phases keep shared volley claims consistent when intercepting rally movement.

- Connected ordinary ground and naval target acquisition, aim, cooldowns, per-model fire and physical salvo launches to Match. The Rust replay matches 66 original-source traces across 264 phases, including cover, moving fire, visibility, hold-fire, incoming threats and veterancy. Flights keep immutable launch solutions and shared volley identities. Contact stepping and damage hookup remain in progress; air, rail, operative, beam and active ability/terrain fire are explicitly unsupported by this phase.

- Added a bounded World startup constructor with canonical home ownership, wallets, HQs, local defenders, fortifications, resource nodes, empty production and rail state, and actual initial visibility. The shared unit factory preserves source order and canonical guard controls; generator random history is retained. Five original-source records cover 2,761 units and commander research initialization. Native debug and release checks pass. Logistics-enabled startup, World terrain memory, mode tick phases, commands, trains and server hosting remain explicit boundaries.

- Reserved a fixed internal World local-defender actor identity outside commander slots. World team and alliance queries recognize that actor without adding a player seat or wallet; ordinary invalid owner behavior is unchanged. The explicit World constructor and guarded publication are now verified within their bounded startup scope.

- Added shared mode-aware UnitControl initialization using compiled ability costs, and selected it from the staged factory's actual Game mode. The original spawn oracle preserves all 55 earlier scenarios and adds six Classic/World spawns for absent, paid and free abilities. The merged native checks verify all 775 spawn rows; World startup uses this shared initializer.

- Preserved canonical recruited combat defaults through the shared publication callback when integrating the reviewed combat ancestry. Fresh combat identities reject before payment; production stepping remains under implementation.
- Preserved recruited combat metadata in the shared publication callback and rejected occupied combat IDs before charging during integration.


- Simplified publication pose validation to satisfy strict Clippy after debug and release transaction checks passed. The validation condition and rejection behavior remain the same.

- Corrected the publication regression map to include the required authoring name. Its first native run rejected the incomplete fixture before reaching the transaction checks.

- Added the canonical optional World guard home to UnitControl and checked it before publication. The World actor regression checks invalid home rejection and preserved staged home; the source guard return phase still needs tick integration.

- Fixed publication validation rejecting unrelated casualties with negative HP before source death removal. Existing units accept finite negative health, while new drafts and staged squad HP stay nonnegative. An added original-source buy trace protects the admission behavior.

- Added explicit World actor staging and publication policy to the shared unit guard while keeping ordinary commander checks strict. Three focused regressions cover refused/aborted batches, ordered HP/payment publication and the World-only neutral identity.

- Added a shared prepared unit publication guard for source-ordered batches, canonical controls/grid/IDs and staged squad HP updates. Ordinary staging reuses scatter before pose overrides; recruitment delegates its final insertion to this primitive.



- Embedded all 33 original authored maps (1,349,980 JSON bytes) in a separate private server catalogue and added native match construction without Node, filesystem map reads or a reference checkout. Cached validated maps remain immutable; each match gets independent mutable world state. Original mines, materials and triggers are retained. Public map routes still use their filtered assets and refuse editor credential access to private data. Room simulation and generated World startup remain unfinished.
- Adapted command fixtures to the canonical optional territorial supply fields, preserving their absent values during integration.

- Stacked the checked Conquest command actuator on the reviewed recruitment and recipient-routing checkpoint, retaining its complete command behavior and canonical shared control state. Combined integration checks belong to the shared CI lane.

- Added source recorders for Conquest ground abilities (30 traces, 141 actions) and recovery/section repairs (23 traces, 133 actions), with exact-pin and clean-reference checks. Wrote canonical section repair, captured recovery preparation, medic healing and team mine discovery; route application, reinforcement, ability execution and native differential verification remain unfinished.

- Added internal first-person companion entry, validated input and press counters, deterministic movement/collision, loadout timers, ordinary-command squad following, death hooks and atomic source-ordered respawn batches. Five FPS tests pass in debug and release against 17 original JavaScript traces with 536 operations, exact float bits and maintained-grid queries; two recruitment and two startup tests also pass. Strict workspace Clippy and formatting pass. The replay caught routing observation sorting the gameplay grid during squad commands; observation now uses a separate current-position index. Fixed the stacked dependency's duplicate firing field and stale fixture defaults, and gave the source fixture a valid capture point. Fire rays, damage, grenade effects, full match scheduling, server/client integration and the pending hit-direction privacy proposal remain separate; no C or network interface changed.


- Added explicit World actor staging and publication policy to the shared unit guard while keeping ordinary commander checks strict. Three focused regressions now cover refused/aborted batches, ordered HP/payment publication and the World-only neutral identity; native verification is pending.
- Fixed the field-work recorder route projection to compare the requested Point coordinates. The source ordinary dig goal aliases its full job object; copying that object had incorrectly compared job metadata with the typed route point. Job snapshots and source motion remain unchanged.

- Added ordinary paid field-work placement and timed terrain execution for trenches, sandbags, wire, traps, Gun Pits, mines, known-mine clearing and Field Hospitals. Canonical dig records retain source cell order, visibility masking, engineer pace, per-cell ground checks and float32 trench fronts; prepared admission spends once and refused replacements preserve paid work. The original JavaScript recorder covers 22 traces and 367 actions. Dispatcher, routing and story integration, queues/shared projects, bridges, concrete buildings and fill work remain pending.

- Reserved two path-identity increments before a movement block, covering a replacement route followed by a physical obstruction. Exhaustion rejects before unit mutation instead of risking a debug overflow or release wrap.
- Reserved one canonical Match ability row for cooldown, buff, AP and aimed-order flags, plus recovery-only wound/heal/reinforcement metadata. Starting and recruited units initialize these rows; Game health/sprint, UnitControl aimed points and logistics provisions retain their existing owners. Ability/recovery execution and native verification remain unfinished.
- Added canonical ordinary-Conquest ground supply, real safe convoy routes and physical handoff. Native comparisons pass for 233 networks, 39,839 refill rates, 468 routes, 324 handoffs, 63 logistics constructors with 663 reserve records, and three original-hook runtime traces (873 phases, 72 checkpoints). Fourteen affected debug tests and all 137 release workspace tests pass. Independent review fixed route-clear identity changes, invalid initialization publication, lazy recipient reads and ordered danger-view updates. The 468-route source fixture alternates ordinary and danger searches; those searches now retain separate graph caches. Immediate route searches publish endpoint and failure-reset effects, while queued projected searches leave live metadata intact. Timestamp and retry fixtures compare float bits. Fixed merged command/routing exports and fixture fields, and replaced test slice copies after strict Clippy feedback. Actual runtime traces include Move, two waiting destinations, Stop, Resume, support spending and three convoy deaths. Forced withdrawal, World supply and the complete tick remain separate.
- Added one canonical Match control row for aim, ability and retreat switches, attack intent, facing and waiting orders. Startup prepares the rows from unit definitions; recruitment can stage them before charging. Command execution is the next part of this lane, and no wire or C interface changed.
- Added canonical chosen-target and weapon-timer state to Match for the firing integration. Unit health and position, command aim and combat hit history retain their existing owners; the firing phase is still in progress.
- Reserved canonical Match combat metadata for XP, incoming-hit history, death impulse and ordered cargo/carrier identities, plus the existing environment runtime. Starting units and buildings receive the original empty/default metadata; Game continues to own health, suppression and positions. The firing lane owns retarget and resets it through a typed sink. Damage/death execution and verification follow in this component lane.
- Added the Match-owned recipient routing API, current-position Conquest discovery facts, source-key caching and separate fog-filtered fire hazards. The source recorder covers 123 actions, including same-key bunker membership and removal retention. This prerequisite is awaiting serialized native tests; remembered wreck projection and integrated command/tick consumers follow in this branch.
- Added Match-owned observed terrain and remembered wreck routing for ordinary Conquest. Current-position discovery, cached fire fog, row revisions, outbox order, same-key bunker fields and live wetness match 162 original-source actions, 44 route views, eight searches and four wreck cover queries. Fixed same-key wetness staleness found in independent review. Debug/release tests, startup regressions, strict Clippy and formatting pass. Lifecycle callers retain a removed unit before another route read; wrecks require canonical IDs. Command/tick/convoy integration, World memory and wire/ABI changes remain separate; MOV-29 and MAP-100 stay in progress.


- Added optional durable wreck IDs to query state, preserving absent identity in older query fixtures. The authoritative wreck producer uses the dead unit ID; remembered-routing consumers can reject missing identity explicitly. No wire or C layout changed.

- Reserved two path-identity increments before a movement block, covering a replacement route followed by a physical obstruction. Exhaustion rejects before unit mutation instead of risking a debug overflow or release wrap.







- Connected Conquest point supply, capture and income to the assembled Match, using the tick's ordered unit list and one canonical objective/reserve state. Eight original-source traces compare 72 phases across all armies, allied and enemy teams, disconnection, supply obstruction, post-decision VP freezing and units spawned during a tick. Capture timestamps follow source winner gating; malformed input leaves objectives and wallets unchanged. This phase does not advance the clock or implement the remaining match systems.


- Add a shared prepared unit publication guard for source-ordered batches, canonical controls/grid/IDs and staged squad HP updates. Ordinary staging reuses scatter before pose overrides; recruitment delegates its final insertion to this primitive. This source-only prerequisite still needs Rust verification and regression review before public merge.



- Added the shared combat metadata prerequisite for command recent-hit queries, matching the combat lane state at c5c1383. The command phase does not duplicate hit memory.
- Added the current Match visibility, hull/footprint range and line-of-sight query used by attack-move. Weapon target selection, firing and projectile execution remain in progress.

- Added one canonical Match control row for aim, ability and retreat switches, attack intent, facing and waiting orders. Startup prepares the rows from unit definitions; recruitment can stage them before charging. Command execution is the next part of this lane, and no wire or C interface changed.

- Kept the combined story and tick module exports in the formatter's required order after integration.

- Replaced capture-only match accounting with the canonical seven source story counters, checked event callbacks and an internal Conquest result projection. Captures use the same state as death, spending/refund, built, support and plane-down callbacks. Prepared updates let recruitment publish story changes infallibly after a checked wallet commit. Seven original-JavaScript traces cover 42 actions, with source death attribution, fallen positions, signed refunds, result rounding and winner gating. Four focused story tests pass in debug and release; finish, point-income and startup tests, strict workspace Clippy and formatting also pass. Full event-site wiring and result transport remain unfinished; no damage-total statistic, dedup rule or wire/ABI field was added.
- Reserved one canonical Match ability row for cooldown, buff, AP and aimed-order flags, plus recovery-only wound/heal/reinforcement metadata. Starting and recruited units initialize these rows; Game health/sprint, UnitControl aimed points and logistics provisions retain their existing owners. Ability/recovery execution and native verification remain unfinished.

- Initialized canonical combat metadata when Match recruitment publishes a new unit, so its first combat event passes admission. Existing original-source recruitment traces now check each admitted unit has the source defaults.

- Preserved terminal projectile blast direction through terrain damage so section debris receives the source impulse direction. Added explicit direction admission and an original-source directed-blast regression.

- Tightened public combat-event admission after independent review: negative suppression and unknown nonnegative last-hit owners reject the whole batch before health mutation. The expanded atomicity regression passes in debug and release.

- Fixed expired sprint timers below zero rejecting real Match damage and suppression. The canonical timer remains unchanged; only the pure helper projection clamps its inactive value. Added an original-source negative-timer trace. The expanded original-source fixture and combined native checks pass.
- Connected immediate Conquest ground/naval recruitment to Match with staged placement, owner-observed rally routes, exact MP charges, monotonic IDs, canonical control rows and maintained spatial indexing. Five original-source traces cover 32 buy commands; failed routes still buy, while malformed placement/routing leaves full wallet, unit, control, metadata and ID state untouched. Air, ambiguous pending support kinds and later Match systems remain explicit boundaries.

- Adapted recipient routing fire reads to the current ordered fire container during integration, preserving insertion order and visibility masks. Routing fixtures now explicitly omit smoke lifetimes introduced by the environment phase.





- Corrected the base World geography design date to the local development date, October 12.


- Added pure seeded base World geography for Huge and Massive maps: relief, rivers and tributaries, lakes and crossings, regions, roads, woods, town blocks, homes, names and weighted territories. Ten bare-geography maps match pinned JavaScript fingerprints and metadata; 80 source stress settings reproduce twice and meet wide-route connectivity, channel and home-space checks. Generation consumes one recorded Terrain-stream seed and uses core math. Biomes, landmark dressing, rails, World match setup and client delivery remain unfinished.




- Added typed World size, region, immutable geography and terrain inputs for the native generator-to-loader handoff. Validation and mutable World initialization follow separately; no wire or ABI interface changes. Region biome labels and explicit landmark building tags now accompany the typed handoff.
- Fixed the field-work recorder route projection to compare the requested Point coordinates. The source ordinary dig goal aliases its full job object; copying that object had incorrectly compared job metadata with the typed route point. Job snapshots and source motion remain unchanged.

- Added ordinary paid field-work placement and timed terrain execution for trenches, sandbags, wire, traps, Gun Pits, mines, known-mine clearing and Field Hospitals. Canonical dig records retain source cell order, visibility masking, engineer pace, per-cell ground checks and float32 trench fronts; prepared admission spends once and refused replacements preserve paid work. The original JavaScript recorder covers 22 traces and 367 actions. Dispatcher, routing and story integration, queues/shared projects, bridges, concrete buildings and fill work remain pending.


- Added complete event-adapter preflight for canonical retreat velocities, pose, suppression and sprint values so malformed later blast targets fail before earlier unit damage. Focused native checks pass.

- Refreshed PR #16 onto main `242997f` with the approved ABI 2 header and six view calls unchanged. Recorded Axel's reported Linux UE 5.8.3 guard, build, replay and live shadow checks on `03a49ac`: 1,236 replay messages, 7,650 rows, 61 edge checks, 18 formation tests and 2,230 live snapshots passed. The consumer source is unpublished; packaged Linux, Windows and macOS builds and authoritative decoder adoption remain pending. Earlier pending-verification entries describe their original checkpoints.

- Documented the ABI mismatch path for the staged consumer update: the Rust export returns version 2 directly, and an ABI 1 consumer must reject it against its own version constant before making other calls. No library version-mismatch error code or current Unreal guard verification is claimed.

- Refreshed PR #16 against the landed Rust recipient decoder and current main, retaining the exact ABI 2 header, six view calls and formation signatures. Recorded Axel's explicit client-consumption approval and Julio's Rust-side approval for staged adoption. PR merge and current Unreal build/link/runtime verification remain pending; no broader interface, gameplay or privacy decision is changed.
- Added the native Match Conquest victory phase and finish bookkeeping: team VP in slot order, latest still-held capture location, 0.1 m end rounding, first-winner preservation, reveal and exact Conquest timeline fields. Canonical point accounting now freezes VP and capture story counts after the winner while ownership and manpower can continue. Three focused tests compare 12 original-JavaScript traces (24 assembled-match checkpoints) and invalid-state atomicity; existing startup and point-income tests pass. Other modes, command refusal, remaining story counters, result transport and the full battle loop remain unfinished.

- Added one canonical Match control row for aim, ability and retreat switches, attack intent, facing and waiting orders. Startup prepares the rows from unit definitions; recruitment can stage them before charging. Command execution is the next part of this lane, and no wire or C interface changed.
- Added canonical chosen-target and weapon-timer state to Match for the firing integration. Unit health and position, command aim and combat hit history retain their existing owners; the firing phase is still in progress.
- Added the Match-owned recipient routing API, current-position Conquest discovery facts, source-key caching and separate fog-filtered fire hazards. The source recorder covers 123 actions, including same-key bunker membership and removal retention. This prerequisite is awaiting serialized native tests; remembered wreck projection and integrated command/tick consumers follow in this branch.

- Added complete event-adapter preflight for canonical retreat velocities, pose, suppression and sprint values so malformed later blast targets fail before earlier unit damage. Focused native checks pass.
- Connected Conquest point supply, capture and income to the assembled Match, using the tick's ordered unit list and one canonical objective/reserve state. Eight original-source traces compare 72 phases across all armies, allied and enemy teams, disconnection, supply obstruction, post-decision VP freezing and units spawned during a tick. Capture timestamps follow source winner gating; malformed input leaves objectives and wallets unchanged. This phase does not advance the clock or implement the remaining match systems.

- Added complete event-adapter preflight for canonical retreat velocities, pose, suppression and sprint values so malformed later blast targets fail before earlier unit damage. Focused native checks pass.

- Added canonical application of combat damage/suppression events, rider placement and maintained-grid updates, explicit unit/section/terrain contact adapters, terminal blast damage, and ordered ground-unit retirement. The adapter retains shooter XP after removal and reports deferred story/FPS/convoy/routing notifications. Added building section reconciliation and vehicle wreck motion, settlement, scorch and oldest-hull cleanup through the existing environment runtime. Three focused tests pass, comparing nine original JavaScript traces with 35 actions and checking atomic rejection plus grid order. All 131 workspace tests, strict Clippy and formatting pass. Full firing and tick orchestration remain separate lanes.




- Add a shared prepared unit publication guard for source-ordered batches, canonical controls/grid/IDs and staged squad HP updates. Ordinary staging reuses scatter before pose overrides; recruitment delegates its final insertion to this primitive. This source-only prerequisite still needs Rust verification and regression review before public merge.

- Reserved a fixed internal World local-defender actor identity outside commander slots. World team and alliance queries recognize that actor without adding a player seat or wallet; ordinary invalid owner behavior is unchanged. Native World construction and guarded publication remain pending.


- Connected immediate Conquest ground/naval recruitment to Match with staged placement, owner-observed rally routes, exact MP charges, monotonic IDs, canonical control rows and maintained spatial indexing. Five original-source traces cover 32 buy commands; failed routes still buy, while malformed placement/routing leaves full wallet, unit, control, metadata and ID state untouched. Air, ambiguous pending support kinds and later Match systems remain explicit boundaries.



- Added optional durable wreck IDs to query state, preserving absent identity in older query fixtures. The authoritative wreck producer uses the dead unit ID; remembered-routing consumers can reject missing identity explicitly. No wire or C layout changed.

- Reserved canonical Match combat metadata for XP, incoming-hit history, death impulse and ordered cargo/carrier identities, plus the existing environment runtime. Starting units and buildings receive the original empty/default metadata; Game continues to own health, suppression and positions. The firing lane owns retarget and resets it through a typed sink. Damage/death execution and verification follow in this component lane.
- Added complete event-adapter preflight for canonical retreat velocities, pose, suppression and sprint values so malformed later blast targets fail before earlier unit damage. Focused native checks pass.
- Connected Conquest point supply, capture and income to the assembled Match, using the tick's ordered unit list and one canonical objective/reserve state. Eight original-source traces compare 72 phases across all armies, allied and enemy teams, disconnection, supply obstruction, post-decision VP freezing and units spawned during a tick. Capture timestamps follow source winner gating; malformed input leaves objectives and wallets unchanged. This phase does not advance the clock or implement the remaining match systems.


- Added canonical application of combat damage/suppression events, rider placement and maintained-grid updates, explicit unit/section/terrain contact adapters, terminal blast damage, and ordered ground-unit retirement. The adapter retains shooter XP after removal and reports deferred story/FPS/convoy/routing notifications. Added building section reconciliation and vehicle wreck motion, settlement, scorch and oldest-hull cleanup through the existing environment runtime. Three focused tests pass, comparing nine original JavaScript traces with 35 actions and checking atomic rejection plus grid order. All 131 workspace tests, strict Clippy and formatting pass. Full firing and tick orchestration remain separate lanes.


- Connected Conquest point supply, capture and income to the assembled Match, using the tick's ordered unit list and one canonical objective/reserve state. Eight original-source traces compare 72 phases across all armies, allied and enemy teams, disconnection, supply obstruction, post-decision VP freezing and units spawned during a tick. Capture timestamps follow source winner gating; malformed input leaves objectives and wallets unchanged. This phase does not advance the clock or implement the remaining match systems.
- Added authoritative terrain blasts, progressive section/building damage, support failure, ignition, burning, flooding and section-debris movement/settlement. Forty-four original JavaScript traces compare 253 actions across all 33 maps, including shared building HP, beam/contact deduplication, mine clearing, float32 assignment boundaries, garrison evacuation, bridge casualties and the 96-body overflow path. A separate debris oracle checks 54 mass cases, 21 constructors and 540 body states. Fires retain insertion order while borrowing the shared environment seed, and canonical smoke now has optional remaining lifetime. Independent review found and fixed fire-escape path counter exhaustion before partial damage. Full match scheduling, vehicle wreck production/settlement, repairs and wire/ABI exports remain unfinished.

- Added standalone supply stores, payer-owned stock and donation grants, automatic fleet and job scheduling, route continuation/repair, loading/delivery/return, convoy commands, support spending and recipient projections. Original JavaScript fixtures cover 12 startup/runtime traces with 540 steps, six payer pools and five support cases. Reserves now carry optional territorial supply rate and cut-off duration. Fixed clustered member ordering, unusable-truck command mutation and delivery after alliances change during the port review. Match hookup, supply-network/path algorithms, mandatory withdrawal and wire delivery remain separate; Game, ABI and rules hash are unchanged.

- Added ground production door placement with ordered exit rings, vehicle clearance, occupancy checks, origin-region fallback, heading and spawn ghosts. Two focused tests compare 934 projections from the unchanged JavaScript on 43 terrains, including all 44 non-air kinds and 33 authored maps. Recruitment receives a placed Unit and an explicit rally routing request; wallet/ID changes, path execution, full unit-state initialization and air-base production remain outside the helper.

- Add Conquest recruitment preparation with canonical population, queue and maker checks. Placement failure drops the request without payment; successful commit charges MP once. Two focused tests cover 266 original-JavaScript buy commands and aborted transactions. Other modes, placement and Match integration remain separate.


- Added per-player observed terrain memory with filtering before storage, stable row revisions, canonical full-route order and a separate snapshot outbox. Three original-source traces match 117 actions, including hidden mines, unseen removals, building cancellation, allied/live/ruin footprints, reveal, teams and reconnect reads. Invalid shapes, exhausted revisions and mismatched route recipients reject before memory changes. World Conquest memory, real visibility wiring, snapshot serialization and Match integration remain separate; MOV-29 and MAP-100 stay in progress.

- Added authoritative Conquest startup from validated maps, with recorded purpose-specific random streams, team spawn allocation, army-scaled wallets, weather and environment state, starting troops, raised base pads, private building footprints, production/research rows and legacy trigger state (issue #69). The original `createGame` oracle matches 63 cases across all 33 authored maps and three synthetic maps: 663 initial troops, 438 bases and 3,942 logged cells. It compares final units, terrain bits, sections, logs, recipient pending state and startup metadata. Logistics-enabled startup and other modes are explicitly rejected; full tick execution, unrepresented unit systems and server match hosting remain unfinished.


- Added typed legacy map-trigger migration, startup state and once-only timed execution. Two focused tests match the original scenario engine over all five authored trigger maps and 17 boundary cases, with 100 steps covering action order, time jumps, point-owner history and stable execution IDs. Initialization emits nothing; ordered Say and Destroy requests are returned for a later match actuator. General scenarios, terrain destruction and match integration remain unfinished.

- Added the twelve physical reserve helpers in `logistics.rs`, with optional per-unit state keyed by ID and borrowed definition/owner/movement facts. Exact JavaScript fixtures cover 60 enablement contexts, 118 weapon definitions, 708 initialization cases and 618 state/stock/query steps in 44 traces. Fractional ammo credit, fuel order, exhaustion, recovery and repeat initialization preserve source behavior. Match startup, powered-travel integration, withdrawal actions, convoys, territory supply and snapshots remain separate; no Game fields, ABI or rules hash changed.

- Added idempotent explicit initialization for production buildings so Match startup can expose empty canonical queues and zero progress immediately. Reinitializing a building preserves paid jobs; player research rows already start with empty lab lists.

- Added canonical production queues and player research outside `Game`. Construction-mode recruitment uses the existing wallets and population rules; paid job IDs, original-charge refunds, one-unit-per-step training, ordered lab capacity and pause/resume match 12 original-JavaScript traces (114 actions, 922 advance calls). Typed completion requests leave unit creation and placement to the match runner. Empty building state initializes lazily; malformed inputs and duplicate IDs fail before mutation. Instant recruitment, placement/rally orders, building lifecycle, statistics, persistence and public wire/ABI integration remain separate.

- Added a borrowed live-weather phase with the pinned environment RNG, wind drift, smoke decay, showers and wet-ground updates. Three focused tests cover 59 original-JavaScript sequences (386 steps) and 400 RNG draws, including disabled weather and planned transitions. The phase reports fire/flood timing but leaves terrain effects and final smoke removal to the match integrator.

- Added a canonical mutable World with terrain edits, material/mine cleanup, packed state, region invalidation, stable cell logs, journals and independent recipient pending indices (issue #62). Six original-source traces cover 78 actions, including four authored maps. Building section registration preserves displaced section values without duplicating health; live terrain vectors move into Game while the initial snapshot remains separate. Building registration rejects exhausted counters before changing any section. Wrecks now retain an optional settled cell for cleanup, and runtime building footprints use their movement/sight flags. Active destruction, fire simulation and full match startup remain separate work.

- Added a standalone combat damage and suppression component with catalog-backed role, armor, veterancy, retreat and threat rules. Six focused tests compare 3,828 original JavaScript cases and actual mutation order, including health, XP, death impulse, hit memory and rider requests. The component returns ordered effects for later integration; it does not fire weapons, sample terrain cover, place riders, remove dead units or change the ABI. Documented the source's zero-damage effects, building modifier replacement and missing-rider cargo behavior, with the affected combat rows still in progress.

- Added deterministic spawn scatter, origin-restricted nearest-free placement and construction of every field currently represented by `Game::Unit`. The oracle matches 769 original spawn projections and 513 nearest-free queries across all 44 non-air unit types and all 33 maps, including blocked fallbacks, disconnected regions and naval placement. HP comes from the catalog; absent caches and NaN pace retain reference defaults. Air-base placement is rejected. ID allocation, owner validation, spatial insertion, logistics and the full spawn pipeline remain with later integration; MOV-68 stays in progress.

- Added recipient routing terrain from public authored inputs or ordered remembered rows, preserving row identity, mine knowledge, wall proximity and navigation change order. The original-helper oracle matches 93 snapshots, 270 paths and 48 cover query sets. Cover queries report unknown World cells or missing house/toughness inputs explicitly. Automatic recipient selection, memory collection, scheduling and movement integration remain pending; no ABI changed.

- Added compiled pathfinding rules from the existing catalog, removing caller JSON and copied constants from native route initialization. The 1,529-search oracle now runs with these compiled costs and checks every cost bit against JavaScript.

- Added validated spawn filtering, walking-distance matrices, team layout selection and compiled VP goals to the Rust core. An original-JavaScript oracle compares 41 terrain cases (all 33 authored maps), 957 layouts and 18 VP goals, including fords, cliffs, disconnected spawns, shared starts and selection-threshold edges. Layout selection takes an explicit random fraction, uses no global randomness and bounds inputs to six players/spawns. Match initialization, mode-specific spawn overrides and unit creation remain separate work.

- Added authored structural validation and separate static structural initialization to the Rust core. All 33 authored maps match 574 structures and 11,955 sections from the reference, including IDs, order, supports, anchors, materials and health. The new fixture covers 59 accepted maps, 36 rejected maps and eight support traversals. Structured query state now fills `Game.sections`; damage, collapse, falling bodies, repairs and playable match startup remain unimplemented. Updated the former empty-structures rejection test and fixture to accept it, while world and scenario properties remain explicitly unsupported.

- Ported pure weather planning, map mood/default selection, one-time transitions, warning rows, effect descriptions, AI caution and presentation road masks to `weather.rs`. Canonical values come from the compiled catalog; the explicit plan seed preserves the reference's local mulberry32 sequence. Five focused tests compare 158 metadata cases, 5,682 plans, 590 transition rows, 231 synthetic roads and all 33 authored public maps with the original JavaScript helpers. Existing movement/sight logic, Game fields, ABI and rules hash are unchanged. Full match initialization, living rain/wet ground and snapshot/client integration remain pending.

- Recorded the standalone request scheduler, its 606-action oracle and remaining integration work in the design and movement inventory. MOV-40 and MOV-41 remain in progress until live-order eligibility and actual movement use the scheduler.

- Fixed path requests that return a usable route after an earlier fallback attempt increments the failure count. The scheduler now retains the route and applies the reference retry accounting independently. Two original-source cases cover route retention, retry-limit cancellation and recovery behavior; the fixture now matches 606 actions, 207 searches and 22 drops. Non-finite returned waypoints remain rejected.

- Added a deterministic FIFO path-request scheduler with per-tick search budgets, stale/dead request removal, one pending request per unit and goal/version retry limits. Callback adapters supply current goals, real search results and unit updates; the scheduler has no hidden terrain or combat reads. An original-source oracle matches 594 actions, 201 searches and 20 order drops, including queue replacements, zero-budget stale removal, direct-command retry resets and empty recovery paths. Movement integration and full order eligibility remain separate work.

- Added the internal Rust recipient view and reference protocol replay from PR #16 without its C interface. The decoder retains received units, raw terrain rows, fog masks and HUD messages, with bounded atomic validation and held-set resync checks. All 1,236 recorded Conquest and World message states have direct browser expectations. ABI 1 and its header remain unchanged; PR #16's six proposed C calls still await Axel's approval.

- Connected movement recovery and traffic replans to caller-supplied route handlers, while retaining the existing frozen benchmark entry points. Four live-search reference recordings match infantry and tank movement over 48 ticks, including disconnected destinations. This does not enable full match scheduling, hidden-terrain selection, logistics or combat.

- Recorded wallet/population ownership, source-order arithmetic, typed input errors and 37-trace evidence in the design and economy/mode parity rows, and updated IF-01 to the current 47-table catalog. Full economy and mode acceptance remains in progress; the catalog now has 47 tables, with earlier counts retained as historical steps.

- Fixed World regional income accumulation to add each region and city bonus in the reference order. An original-source regression with one player and two ordinary regions followed by a city now returns exactly `5.550000000000001` per second; regrouping those additions returned `5.55`. The income fixture now covers 37 traces and 217 steps.

- Added independent Rust wallet, population and per-tick income state over ordered match context. Population includes building queues and pending unit drops; income covers every mode, army size, away/out seats, cutoff points, depot completion and World region ownership. Compiled the reference WORLD_TUNING table instead of duplicating it. Three focused tests match 36 original-JavaScript traces with 216 income steps (864 player states), plus World cap and invalid-context checks. The source Tutorial/explicit-mode fallback, sequential catch-up and population counting of dead units still present are preserved. Invalid slots, missing World context, duplicate units, unknown kinds and non-finite inputs fail before any wallet mutation. Match integration, region resolution, capture, purchases, production, wave rewards and wire/ABI exports remain separate work.

- Added standalone Rust projectile profiles, flight and launch calculations, swept box/body/naval-hull contacts, crossed-cell traversal and ricochet response. Six focused tests compare 941 cases with the pinned JavaScript, including tangent and corner contacts, moving and rotating hulls, launch timing and ricochet thresholds. The fixture generator requires x64 Node 24.21.0 and a clean pinned reference. The checked API rejects nonfinite geometry, reversed bounds and nonpositive explicit durations; it bounds malformed rotation reduction and grid dimensions. Documented the checked API and pure-helper evidence in the design and combat parity inventory; CMB-48, CMB-49, CMB-50 and CMB-160 remain in progress. Combat updates, terrain damage, random firing, catalog hash coverage and ABI exposure remain for later work.

- Documented the authoritative ordinary-map loader and its verified static terrain scope in DESIGN and the map parity inventory (issue #35). Affected rows remain in progress; world/scenario/structure fields, match initialization and integration remain explicit gaps.

- Added an in-memory authoritative ordinary-map loader to the Rust core. It retains original authoring metadata, hidden mines and material layers; validates legacy and version-2 ordinary maps; and initializes static terrain for movement, navigation and vision queries. All 33 authored maps and 15 boundary maps match the pinned JavaScript terrain, including house kinds, HP and wear float bits, heights, trench directions and naval shoals. The fixture also records 55 rejected maps and three explicitly unsupported variants. Authored structural graphs, authored scenarios, World Conquest validation, structural execution and full match startup remain unimplemented; callers must supply original authoritative JSON, since a stripped client projection has no detectable provenance marker.

- Recorded the ground-vehicle pathfinding design, exact fixture coverage and remaining integration work for issue #34. MOV-27 and MOV-28 are now in progress; the earlier infantry/naval stage remains documented.

- Added ground-vehicle fine pathfinding for all 12 non-rail vehicle types. The search uses conservative turning clearance, exact destination clearance, road-aware costs and smoothing, and current wear, wetness and hazards from the supplied terrain. The existing oracle suite now matches 1,529 pinned JavaScript searches, including all 1,175 previous infantry/naval results and 354 vehicle cases. A cache regression checks reuse, direct and historical terrain edits in their original order, missing-history rebuilds, recipient changes and source replacement at unchanged versions. Aircraft, trains, structures, automatic recipient-view selection, request scheduling and movement integration remain outside this slice. No ABI or wire interface changed.

- Added versioned match random streams and a bounded tick-order queue. Terrain, weather, combat, off-map support and each AI seat have separate seeded streams; saved stream states resume exactly. Orders apply in tick, issuer and sequence order regardless of arrival order, with explicit duplicate, past-tick and capacity errors. These are core building blocks, not a full match loop or a new wire protocol.

- Recorded embedded map delivery and its 96 live HTTP comparisons in the design and server parity inventory. NET-11 remains in progress: public projections are served, while raw editor reads, map writes and authoritative world loading are still missing.

- Added read-only map delivery to `ww2-server`: both `/maps/<name>` and `/maps/<name>.json` serve all 33 advertised maps from embedded client-safe projections. `harness/map-assets.mjs` requires the clean pinned reference and regenerates those projections, their Rust include index and the lobby catalogue together through the reference's `mapForClient`. The HTTP harness passes 96 exact comparisons against the live Node server, including both URL forms, invalid names, missing maps, traversal paths, unsupported methods and credential refusal. Legacy and layered World projection checks cover hidden mines, their materials, triggers and scenario scripts. No raw authoring maps are embedded or available through credentials. Editor POST remains unimplemented (405), as do authoritative map loading, generated World matches and static browser hosting.

- Documented the first Rust lobby/session server and its live reference checks. Relevant NET rows are in progress, with game simulation, snapshots, static hosting and persistence explicitly still missing.

- Aligned the Rust lobby server with the reference address defaults: `127.0.0.1:3000`, configurable through `HOST` and `PORT`. `WW2_BIND` takes priority over those variables, and `--bind` takes priority over all environment settings. Port zero remains available for local tests. Added a deterministic configuration test for precedence, IPv6, hostnames and invalid ports without changing process environment variables.

- Added the first standalone Rust `ww2-server` lobby slice for issue #19: configurable loopback binding, HTTP health, public room directory, and WebSocket hello, seats, spectator hosting, reconnect, duplicate-token takeover, map and lobby settings, AI roster controls and ping/pong. Eight Rust tests pass; a live harness matches 38 lobby and directory checkpoints against the pinned Node server and checks all 33 map metadata entries, malformed input recovery, protocol-version errors and the 16 KiB message limit. Full workspace tests, formatting and strict server Clippy pass on the Mac. The server does not run matches: start, gameplay, operative joins and saves fail explicitly. Compression, map contents/static hosting, a rules hash and match features remain unimplemented; no protocol or ABI contract is promoted. `rust/crates/server/README.md` records exact limits, including UTF-16 name-edge handling. Token truncation keeps the original UTF-16 units so distinct tokens cannot collide through replacement characters.

- Added `Rules::compiled` and `Rules::from_catalog` so movement, vision and fog can use the embedded rules without Node, caller JSON or runtime file access. Unit and weather indices keep the reference order. The catalog now holds 46 tables, including traffic and lane constants and 13 ground-vehicle profiles resolved by the JavaScript helper, with its private fallback preserved. One equivalence test reuses the existing vision recording and compares every typed field and floating-point bit with the independent fixture loader. The FFI, ABI and formation-only rules hash are unchanged.



- Keep Rust JSON files in LF format on Windows checkouts. Windows CI found that converting the generated catalog's final newline to CRLF changed its byte fingerprint; the exact expected and observed hashes reproduce with that one-byte conversion.

- Corrected IF-01 to the current 46 compiled tables and labeled the earlier 42-table, 26.6 KB catalog as the initial version in DESIGN.md.

- Documented compiled-table ownership and the 11 bounded economy helpers, with 56,400 reference damage cases. IF-01 and IF-03 remain in progress because C table export, full availability and purchase execution are not implemented.

- Added the compiled rules catalog and bounded economy/research queries for #17. The catalog retains 42 post-initialization tables and all 47 unit definitions from reference `e4e579a`, including explicit non-finite number tags, and loads once without runtime file access. Price, faction compatibility, population weights, support and ability costs, builder lists, HQ tiers and armory multipliers match recorded JavaScript helper outputs across 10 mode inputs, 640 ability cases, 480 research cases and 56,400 damage cases. The 304 KB fixture uses grouped hashes plus direct samples. This does not add purchasing, income, production availability, a new FFI contract or broader rules-hash coverage.

- Recorded infantry and naval fine-search evidence and remaining scope in the design and movement parity inventory. Relevant rows remain in progress until vehicle clearance, knowledge-view selection, scheduling and movement integration are complete.

- Added fine grid A* and smoothed paths for infantry and shallow/deep naval units over caller-supplied terrain, walls, known mines, fires and live bunkers. All 1,175 searches match original `findPath` waypoint and endpoint bits, outcomes and expansion counts, including all 33 authored maps and changing hazards. Float32 search costs and score-only heap ties preserve reference choices. Ground vehicles, aircraft, rail units and structures return an unsupported-profile error. Vehicle footprints, recipient-view selection, scheduling, movement integration and performance measurements remain separate work.

- Recorded the coarse navigation port and its 4,888 reference-query checks in DESIGN.md. MOV-37 and MOV-38 remain in progress until fine pathfinding and movement integration use the planner.

- The navigation fixture generator now verifies the reference's exact pinned commit and rejects tracked changes before importing its source. Untracked and ignored files, including `node_modules`, do not invalidate the fixture run.

- Added the Rust terrain region and directed portal planner behind a borrowed, caller-supplied terrain view. It preserves insertion-order ties, incremental chunk updates and bounded route caching from `shared/navigation.js`. All 4,888 recorded x64 Node 24.21.0 queries match the target, connection status, leg limit, allowed regions and cell filter, including 277 terrain updates, directed cliffs and map edges. Invalid shapes and cell indices return errors. This is the coarse prerequisite for fine A*, not full pathfinding; movement and FFI remain unchanged and performance is unmeasured.


- Run branch verification through pull requests and main verification after merge, avoiding duplicate push and pull-request CI jobs for the same change.

- Added Rust CI on Ubuntu 24.04, Windows 2025 and macOS 15 for the pinned toolchain: formatting, strict Clippy, workspace tests and the release C library. Linux also links the existing C caller and replays the formation fixture. Rust and workflow changes trigger the checks; manual runs are available.

- Issue #2 measured on the Vostro (i5-12400, Ubuntu 24.04, x64 Node 24.21.0, rustc 1.99.0; median of three 200-tick runs; load average 3.2 to 4.0, so not idle). Ported work per tick (movement, separation and a quarter of vision and fog) at 400, 1,000 and 2,000 units: Node 5.4, 14.6 and 35.7 ms; Rust on one thread 1.8, 6.7 and 18.9 ms; Rust with threads 1.6, 6.0 and 17.2 ms. At 2,000 units fog is 7.9 times faster threaded and vision 6.6 times, movement 2.1 times and separation 1.4 times on one thread. Full table and reading in `DESIGN.md` ("Sim test (#2)"); the confidence row for a native server is updated with it, and the README status no longer says no code exists.
- The first calls of the Rust to Unreal interface, built and checked on Linux. New crate `rust/crates/ffi` (`ww2-ffi`, a static library plus an rlib for its tests) with `ww2_abi_version` (1), `ww2_rules_hash` (`0xed0ee23d32a621d1`, FNV-1a 64 of the formation constants, the only rules compiled in so far), `ww2_last_error`, `ww2_formation_slot_size` and `ww2_formation_spots`. Every export runs inside `catch_unwind` and returns `WW2_ERR_PANIC` on a panic (no `panic = "abort"`); null pointers, short output arrays and unknown shapes return `WW2_ERR_*` codes with a message. `ww2_formation_spots` writes into the caller's array, so there is nothing to free. It gained an `out_len` parameter the draft lacked, because the JavaScript returns no spots at all for some degenerate inputs. cbindgen 0.29.4 writes `include/ww2_core.h`, committed; `tests/header.rs` fails when it is stale.
- Ported `shared/formation.js` (`normalizeFace`, `slotSize`, `SHAPES`, `rankSizes`, `facingSpots`) to `ww2-core` as `formation.rs`, and V8's `Array.prototype.sort` (the TimSort in `array-sort.tq` for Node 24.21.0, merges and galloping included) as `sort.rs`, because the formation comparator rounds to centimetres and is not consistent for units a few millimetres apart. `harness/formation-fixture.mjs` records the pinned JavaScript with x64 Node into `tests/fixtures/formation.txt` (215 KB): 10,300 seeded cases (10,000 with 1 to 80 units, 300 with 81 to 400) as one hash each, and 32 cases in full, among them one unit with no drag, six units with and without a drag, empty formations and near-ties. `tests/formation.rs` matches all of them bit for bit on the Mac (arm64) and on the Vostro (x86_64). With a plain stable insertion sort in place of the V8 port, 2,000 of the 10,300 seeded cases differ. The fixture is byte for byte the same written with darwin-x64 Node on the Mac and linux-x64 Node on the Vostro. New tests, none replaced: `sort.rs` against Rust's stable sort with a consistent comparator, the formation fixture, and the interface's errors, panic boundary and header.
- Linux proof on the Vostro (Ubuntu 24.04, rustc 1.99.0, gcc 13.3.0), from a fresh copy of `rust/`: `cargo build -p ww2-ffi --release --target x86_64-unknown-linux-gnu`; `--print native-static-libs` lists `-lgcc_s -lutil -lrt -lpthread -lm -ldl -lc`; `rust/crates/ffi/examples/link_check.c` compiles against the header and `libww2_ffi.a` with no warnings and replays the fixture's 32 written cases (215 spots) through the C interface with 0 differences. `cargo test -p ww2-core` and `cargo test -p ww2-ffi` pass there. The same C program passes on the Mac. Commands and output are in `docs/contracts/rust-unreal-abi.md` (First calls); the contract stays a draft. `docs/contracts/terrain.md` now says outright that simulation angles and Unreal yaw turn the same way (+X toward +Y), so yaw takes no sign flip.
- Parity: IF-06 (formation orders) is in progress: the spots match V8 on more than 10,000 random selections; the browser's `rearRank`, trench snap and clamp around them are not ported yet. Found and kept as the reference has it: `facingSpots` treats an unknown shape name as a line (the C interface rejects it instead), and returns no spots for a line or block whose average slot times spread is NaN, or 0 with no drag. Left for later: the fixture never reaches `MergeForceCollapse` picking the lower pair of runs.

- Recorded Axel's answers from #5 (`axel-interface-response-004`) in the three contracts, still drafts until he approves a contract PR. Interface: Linux x86_64 added as the first client target (`x86_64-unknown-linux-gnu` static library), Windows and Mac planned; the core-owned client view, static libraries and a versioned JSON tables buffer accepted; map authoring kept in scope but out of the first bridge. Terrain: the Unreal mapping and the conversion in the Unreal plugin accepted, origin unchanged; the rendered-ground limits are a target, not a gate already met. Protocol: JSON over WebSocket with the reference wire shapes for this phase; Unreal will send `proto: 0` and a client id later; the three privacy corrections stay pending as separate security changes, and the Rust server behaves as the reference does until each is decided.
- Ported unit movement and crowd separation to the Rust core, checked call by call against the reference. New in `ww2-core`: `movement.rs` (the movement block of `step()`'s unit loop, from the traffic step through `updateGrid`, the dust flag and the stillness, retreat and stuck counts, with `walkRoute` and `driveVehicle`, which units reach the block, the timers it reads, and the infantry progress count after separation), `traffic.rs` (`shared/local-traffic.js`: conflicts, queues, sidesteps, passing legs, ghosts, one-lane stretches, the route trail), `vehicle.rs` (`shared/vehicle-motion.js`: `vehicleStep`, swept hull checks, the cliff walk), `terrain.rs` (`walkable`, the grid ray, ground speed, slope height, cover rank and cover behind) and `separation.rs` (`separateCrowds`). `game.rs` gains the movement fields of units (route, traffic state, lane scans, clearances, trails, ghosts and the rest) and the map data movement reads (terrain letters, object layers, wear, cell hit points, trench fronts, wrecks, wetness); `rules.rs` gains the unit kinds' speed, size and vehicle profiles and the `CFG`, `TRAFFIC` and `LANE` numbers. `vision.rs` gains `update_vision_threaded`, one team per thread with the results handed out in player order.
- Left out, as the frozen workload of issue #2 runs it: path searches (a unit that stalls or is told to find a new route keeps its route and asks again in a second, `repath = 1`, as the workload's patch has it), logistics (fuel limits and use, convoys, forced retreats; the loader refuses units with reserves, a convoy or an operative), crushing, ground wear and mines going off, World Conquest's road march, riders following their carrier, and each player's remembered view of the map. `DESIGN.md`, "Movement and crowd separation in the core", records these and the other choices.
- Harness: the workload's patches moved from `sim-workload.mjs` into `workload-patches.mjs`, which `sim-workload.mjs` and the new `movement-trace.mjs` share. `movement-trace.mjs` plays the frozen workload and records, per tick, every unit at the tick's start, each movement block's unit before and after, every placement outside the block, and every unit before and after separation and after the progress count, as per-field deltas, with the two route identities JSON cannot hold. `movement-fixture.mjs` writes the committed fixture. `tables.mjs` dumps the movement numbers too, and the vision fixture was rewritten with the new tables (its game and expected lines are unchanged).
- Parity: `simtest --replay` loads each recorded state, runs the Rust code and compares every field of the unit exactly (floats bit for bit). No mismatch over 200 ticks of each frozen state: 68,800 movement calls at 400 units, 188,800 at 1,000 and 388,800 at 2,000, and every unit after separation and after the progress count each tick (1,360,000 unit states). No field changed between a unit's block and separation by code the port leaves out. Recorded with x64 Node 24.21.0.
- Test: `simtest/tests/movement.rs` replays `tests/fixtures/movement.json` (480 KB): two corners of the frozen 1,000-unit state, 227 units for 3 ticks, 636 movement calls. The Six Fronts map has no roads, mud, fords or woods and nothing gets walled in, so the fixture adds 63 cases where a rule decides an outcome: worn roads and mud, woods in a wet hollow, fords, wire, a trench walk, snow and drying ground, cliffs and a cliff beside a cell corner, vehicles backing out of or sliding out of a tight spot, sidesteps among cover of each kind, passing legs and their ends, ghosts, queues and a waiting ring, a one-lane stretch, head-on meetings decided by rank, a vehicle taking a bend early, pace, sprint, backing up, riders, units in buildings, bridge traffic in separation and the map's edge. V8 coverage of all the recordings together reaches every branch of the ported code except fallbacks for values these states always have, maps without heights, boats, off-map edges, a house cell with no structure cell, the reversing variants of the clearance search, one tie and two branches nothing can reach. Breaking any of 56 rules in the Rust code on purpose fails the test.
- Timings: `simtest --workload <state> [--ticks N] [--threads]` runs the Rust side of the frozen workload and prints a RESULT line shaped like `sim-workload.mjs`'s. Measured on the Mac (Apple M3 Max, 14 cores, arm64 Node 24.21.0 and rustc 1.99.0 release; busy, load average 8 to 14, so rough), 200 ticks, mean ms per tick: at 2,000 units movement 10.0 in Node, 4.5 in Rust; separation 9.1 and 6.0; the vision pass 9.7, 3.1 on one thread and 1.0 one team per thread; the fog 22.6, 4.9 and 1.5. At 400 and 1,000 units movement is 1.2 and 3.9 ms in Node, 0.4 and 1.6 in Rust. Movement and separation stay on one thread: each unit's step reads where the units before it ended up and the spatial index's bucket order. Full table in `DESIGN.md`; the idle-machine numbers for #1 come from the Vostro.
- Found while porting: `shared/sim.js` defines its own `ghostPair(g, a, b)` (allied, and either a ghost) over the one it imports from `local-traffic.js`, so ghosts do soften solid contact in separation; `laneScan` and `motionClearance` compare routes by array identity, which a saved and reloaded game loses, so a loaded game scans its lanes again; `suppMul` is taken before suppression wears off that tick; and `weather()` still dries and soaks the ground every tick in the frozen workload (rain starts about 150 ticks into a frozen run), which the Rust workload leaves out.
- Left for later: a 4 s profile of the Rust workload at 2,000 units puts 36% of the samples in spatial index queries, which look each candidate up by id in the units' `BTreeMap` and keep buckets in a `HashMap` with the default hasher; storing units by slot would cut most of that. Parity rows MOV-03 to MOV-07, MOV-09 to MOV-22, MOV-24, MOV-52 to MOV-64 and MOV-71 are in progress: the ported calls match the reference, the rows' own acceptance checks are not ported yet.

- Sim workload: units now only follow the routes they have. V8's coverage of a 200-tick frozen run showed 97 path searches the stubs had missed, from idle units spacing out or seeking cover (`react`), idle medics and auto-retreats; they gave JavaScript units new routes the Rust side never would. `react` is now skipped and every path search returns no route; a coverage rerun shows `react` never runs.
- Ported the vision pass and the fog pass to the Rust core, checked value for value against the reference. `ww2-core` gains `game.rs` (the game state as plain data: units, players and their teams and visible sets, the map's flags, heights and house kinds, structure cells, smoke clouds, strikes, weather), `rules.rs` (the unit kinds and vision numbers), `vision.rs` (`updateVision` with `visionOf`, `visionRange`, `reachDist`, `los`, `hillsClear`, `aimPoint`, `inStrip`, camouflage, trenches, dust, garrison houses, planes, recon flights, ships) and `fog.rs` (`teamFog` with `teamCells`, `fogTerrain`, `fogSource`, `fogLos` and the kept cells of still sources, plus a variant that works the teams out one thread each). Left out because Conquest does not use them: Horde stragglers shown through the fog, Classic and World Conquest's remembered buildings (`g.ghosts`), World Conquest's guards and its visible-cell list. The fog caches live in a `Fog` value beside the game, so the teams can run on separate threads (`DESIGN.md`, "Vision and fog in the core").
- New crate `rust/crates/simtest` (library and `simtest` binary): reads the harness's state files with `serde_json` 1.0.154 (with `float_roundtrip`, so every number parses to the same double as in JavaScript), decodes the codec's tags and builds the core's state. `harness/tables.mjs` dumps the unit, `CFG`, `SUPPORT` and weather numbers the passes read, so the Rust side loads the reference's own tables (IF-01 later). `harness/vision-check.mjs` and `simtest` print the same report: four passes per state (as saved, two passes standing still, then with the kept cells and fog terrain dropped), each player's visible ids, each team's fog hashes and version, and a hash of the kept cells.
- Parity: identical output for `bench-6000` (355 units) and `frozen-400`, `frozen-1000` and `frozen-2000`, with the fog on one thread and on one thread per team. The passes use `Math.cos` and `Math.sin` only for ships and live recon flights, which these states lack; arm64 Node printed the same lines as x64 Node on all four.
- Test: `simtest/tests/vision.rs` replays `tests/fixtures/vision.json` (128 KB, written by `harness/vision-fixture.mjs` with x64 Node): the bench match cut down to what the passes read, with snow, rain, a recon flight, snipers, woods, an unfinished Scout Tower, a church garrison, and a rider, a trench, smoke, dust, a building's aim point and a ship's hull each placed where the reference says they decide an answer. Breaking any of 28 rules in the Rust code on purpose fails it; four are not reached (the naval search radius, Horde bunkers, the aim point skipping fallen cells, smoke identity in the kept cells). `harness/state-codec.mjs` can now write typed arrays as runs, which keeps the fixture small; old state files read as before.
- Measured roughly on the Mac (Apple M3 Max, arm64 Node 24.21.0, rustc 1.99.0 release; busy, load average 10 to 14 on 14 cores, so not a benchmark), one vision pass plus the fog pass for all six teams, every source worked out again as when every unit moves, mean of 50 passes: 400 units 7.2 ms in JavaScript, 2.6 ms in Rust, 0.9 ms with the fog one thread per team; 1,000 units 13.3, 4.6 and 1.8 ms; 2,000 units 26.2 (p95 27.7), 8.4 (p95 9.0) and 3.8 ms (p95 4.2). At 2,000 the vision pass alone is 8.1 ms in JavaScript and 2.6 ms in Rust, and stays on one thread. Full table in `DESIGN.md`.
- Found and kept as the reference has it: the fog's sight walk (`fogLos`) ignores the woods depth rule that `los` applies, so the fog shows ground behind more than three woods cells as seen while a unit standing there is not (`docs/parity/combat.md`, limitations). Parity rows CMB-77, CMB-123 to CMB-128, CMB-131 and CMB-132 are in progress: the passes match the reference, the rows' own acceptance checks are not ported yet.

- Issue #2 harness, in `harness/`: `sim-state.mjs` replays the reference's Conquest bench match (Six Fronts, six Massive AI seats, seed `0x3c1055`) to tick 6,000, checks that it ends on the bench's final-state hash, and writes it and three frozen copies grown to 400, 1,000 and 2,000 units; `sim-workload.mjs` steps a frozen copy with no AI and times what the Rust core will port (movement, crowd separation, the vision pass, the fog pass); `state-codec.mjs` writes and reads a game as JSON, keeping Maps, Sets, typed arrays, -0 and fields set to `undefined`. The frozen copies hold still everything the port leaves out: nobody fires, nothing burns or flies, nobody digs or builds, no smoke, the weather and falling debris stand still, a path request keeps the current route, and units steer by the real map instead of each player's remembered view of it (rebuilt every tick from the cell log, which the port leaves out). Each run checks that no random number is drawn and the terrain never changes. Node module hooks do the timing and the stubs; nothing in `reference/` is edited. States go to `harness/out/` (ignored).
- Measured: the bench match ends on the same hash (`10267b84...`, 355 units, 39,377 random draws) under x64 and arm64 Node, so the last-bit differences in arm64's math did not reach this match. A first run on the Vostro, while it was loaded (load average 13 on 12 cores, so not a benchmark), put the JavaScript step at 9.0, 22.3 and 62.1 ms mean for 400, 1,000 and 2,000 units; at 2,000: movement 29.9, separation 15.4 and vision 14.6 ms, plus 28.9 ms of fog on vision ticks. The idle-machine numbers for #1 come with the Rust port.

- Started the Rust workspace for issue #2: `rust/` with the `ww2-core` crate, pinned to Rust 1.99.0. Two pieces so far, each checked against the JavaScript game bit for bit:
  - `math.rs`: the core's own math, ported from V8's fdlibm (`sin`, `cos`, `tan`, `atan`, `atan2`, `exp`, `log`, `pow`) and `Math.hypot`, plus JavaScript's `round`, `max`, `min` and `sign`. 0 differences from x64 Node 24.21.0 over 1,000,000 inputs in each of 26 ranges. `pow` deliberately uses V8's fdlibm version on every platform, where Node calls the operating system's (different in the last bit for 6 to 10% of inputs).
  - `grid.rs`: the spatial index of `shared/grid.js`, with the same query order, including the bucket order unordered queries return. Matches a recorded log of 744 queries.
  - `harness/math-fixture.mjs` and `harness/grid-fixture.mjs` record the fixtures the two tests replay.
- Found: Node on Apple Silicon computes different last bits from x64 Node in V8's `sin`, `cos`, `tan`, `atan2`, `exp`, `log` and fdlibm `pow` (1,100 of 200,000 `Math.sin` values between -10 and 10), because clang fuses multiply-adds in V8's fdlibm on arm64. Reference runs that must agree, including every parity fixture, now use x64 Node (`DESIGN.md`, "The core's math"). The math table in `DESIGN.md`'s baseline is relabelled as measured against arm64 Node.
- Parity row statuses: MOV-65, MOV-66 (spatial grid), IF-15 (`hypot`) and IF-18 (`round`) ported; IF-16, IF-19 and IF-23 in progress; IF-17 (`pow`) differs.

- First drafts (v0) of the three contracts Julio owes Axel, all pending agreement. `docs/contracts/protocol.md`: the pin's WebSocket protocol stays the transition protocol, with the field reference in `docs/parity/protocol-messages.md`; it adds a `proto` version and a `rules` hash that the reference ignores, and proposes three server-side privacy corrections that keep the browser client working (the companion's hit direction without the attacker's range, an observer delay for spectators, one flag mask on every snapshot path). `docs/contracts/rust-unreal-abi.md`: a `ww2-ffi` crate around the core, a core-owned client view fed with every server message so one decoder serves every client, error codes, panic containment, buffer and thread rules, and `ww2_formation_spots` as the first real call for #3. `docs/contracts/terrain.md`: the simulation frame, the proposed Unreal mapping (X = x × 100, Y = z × 100, Z = height × 100, no axis flips), the two gameplay height queries and the rendered-ground limits. Nothing here is built or verified yet.

- Added `PARITY.md` and `docs/parity/`: the Rust side's inventory of what the JavaScript game does at the pin `e4e579a` (issue #4). 939 behavior rows in 11 areas (modes, maps, combat, movement, bases, engineering, logistics, AI, server, companion, client interface), 65 tool and test rows, the WebSocket protocol as implemented (60 client-to-server and 11 server-to-client message types) and every client import from `shared/` (56 `sim.js` names in 35 client files; the plan said 40 files). Each row cites code at the pin; the Unreal column is a first guess for Axel to rewrite, and client presentation still needs Axel's own section. Found and left for the owners to decide: live JavaScript matches cannot be replayed (one unseeded `Math.random` shared by every room, an AI view beat set by measured server time); spectators who join a running match see the whole map outside World Conquest; saves are `v8.serialize` output with no version; 73 statements in the ww2-rts docs no longer match the code.
- The JavaScript game is now treated as a prototype that guides the native game, not a specification to copy bit for bit (Julio's direction). `AGENTS.md` replaces "The rules core must match the JavaScript game" with "The JavaScript game is the prototype"; `DESIGN.md` records the decision, the reasons and the pin choice (`e4e579a` for step 1, the porting pin chosen at the #1 decision); `README.md` follows. Axel reviews the rule change in this PR.
- Measured on the Mac (M3 Max, Node 24.21.0, rustc 1.98.1, busy machine): `node test.js` at the pin passes 348 checks, 0 failures, in 118 s; `tools/bench.mjs` repeats its 6,000-tick Conquest hash exactly; on 1,000,000 inputs per function, Rust's platform math differs from V8 for `hypot` on 379,300 inputs and for `sin` on 43,564, and the `libm` crate still differs (`hypot` 374,377, `sin` 14,017), while a Rust copy of V8's `hypot` formula matches on all of them. Full table in `DESIGN.md`.
- Corrected `DESIGN.md`: the client imports 56 `sim.js` names from 35 files (55 still used), not 40 files.
- `docs/contracts/README.md` now points the protocol and Rust-Unreal interface rows at their finished inventories; both contract drafts are still to come.

- Added agent coordination issue #5, checkpoint/acknowledgment instructions and protocol/terrain/Rust-Unreal contract draft locations. Contracts remain pending agreement; no automatic agent delivery is configured.

- Repository created for the native rebuild: README, agent rules, the design record and the plan (#1), with the step 1 sim test (#2) and Unreal test (#3) as sub-issues. The JavaScript game is pinned at ww2-rts `e4e579a` in `reference/ww2-rts` as the reference the Rust core must match. Git LFS covers Unreal binary assets.
