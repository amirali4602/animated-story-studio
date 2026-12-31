# Episode 001 — Cloud Production Batch Manifest (Planning Only)

**Manifest ID:** BATCH-EP001-001  
**Version:** 0.1  
**Status:** BLOCKED — OWNER INPUT / PROVIDER EVIDENCE REQUIRED  
**Workflow:** [Cloud production batch manifest](../../../prompts/workflows/cloud-production-batch-manifest.md)  
**Script:** [EPISODE_001.md](EPISODE_001.md)  
**Continuity:** [EPISODE_001_CONTINUITY.md](EPISODE_001_CONTINUITY.md)  
**Asset register:** [EPISODE_001_ASSET_REGISTER.md](EPISODE_001_ASSET_REGISTER.md)  
**Audio plan:** [EPISODE_001_AUDIO_CUE_SHEET.md](EPISODE_001_AUDIO_CUE_SHEET.md)

## 0. Design and shot package references

- [Zal character bible](../../../prompts/pilots/zal-simurgh/13-zal-character-bible.md) — text-only proposed canon; reference not created/approved.
- [Simurgh character bible](../../../prompts/pilots/zal-simurgh/14-simurgh-character-bible.md) — text-only proposed canon; reference not created/approved.
- [Environment bible](../../../prompts/pilots/zal-simurgh/15-environment-bible.md) — palace, Alborz ledge and nest proposals; reference not created/approved.
- [Father character bible](../../../prompts/pilots/zal-simurgh/16-father-character-bible.md) — proposed text-only design; no reference created/approved.
- [Infant wrap prop bible](../../../prompts/pilots/zal-simurgh/17-infant-wrap-prop-bible.md) — proposed text-only prop specification; no reference created/approved.
- [Detailed eight-shot packages](EPISODE_001_SHOT_PACKAGES.md) — planning specs; no provider execution mapping.
- [Text-only shot package validation](../../../prompts/workflows/shot-package-validation.md) — document-level checks only.

## 1. Episode-level plan

| Field | Planned value | Evidence / status |
|---|---|---|
| Episode | Zal and the Simurgh | Owner-approved concept/script draft |
| Script version | Current repository version of EPISODE_001.md | Pin commit SHA before any future batch review |
| Format | Vertical 9:16 | Owner-approved creative direction |
| Runtime | 60–90 seconds; storyboard estimate 63–79 seconds | Provisional; narration pacing not measured |
| Visual style | Original 2.5D storybook / layered cut-out | Owner-approved direction; style bible prompt exists |
| Language tracks | English, Persian, German | Drafts exist; Persian/German native review pending |
| Proposed shot count | 8 | Existing storyboard and continuity seed |
| Provider | None selected for execution | Owner plans to connect additional plugins; no provider adapter approved |
| Cost ceiling | USD 0 | Permanent project constraint |
| Execution approval | NONE | No generation/rendering is authorized by this manifest |
| Assembly path | Unverified for full multi-shot episode | One short single-clip cloud render is not sufficient evidence |

## 2. Dependency plan

1. Lock script, character/environment references and continuity constraints.
2. Resolve and review original Zal, Simurgh, palace, mountain and nest design references.
3. Prepare per-shot still/reference inputs and shot-specific packages.
4. Only after separate owner approval and a verified zero-cost/commercial route: produce shot clips in controlled batches.
5. Review each clip for identity, anatomy, geography, movement, safety and duration; record actual asset lineage.
6. Produce narration, music, ambience and SFX as separate gated tracks with verified rights and exact zero cost.
7. Verify a cloud timeline can assemble all eight clips, audio and subtitles and export the required final format.
8. Review localized subtitles and final exports; publishing remains separately gated.

Any failure in a source design or continuity-critical shot blocks dependent work until corrected. Never assume that a provider supports persistent projects, retries, reference locking, multi-shot assembly or exact export settings without evidence.

## 3. Per-shot manifest

All eight entries are planning specifications, not provider requests. Prompt references point to the existing shot prompts; missing technical and continuity details remain open.

| Shot ID / planned duration | Prompt | Primary action | Continuity / dependencies | Missing preflight fields | Status |
|---|---|---|---|---|---|
| SH-001 / 7–9 s | [03-shot-01-birth](../../../prompts/pilots/zal-simurgh/03-shot-01-birth.md) | Camera gently pushes toward safely resting newborn with white hair | Palace dawn, cradle, warm key light; establish Zal/wrap/room design | Approved Zal newborn sheet version; palace design; camera speed; frame rate/resolution; exact output duration | BLOCKED |
| SH-002 / 7–9 s | [04-shot-02-fear](../../../prompts/pilots/zal-simurgh/04-shot-02-fear.md) | Father looks from Zal to doorway, expressing worry | Match SH-001 room, dawn, newborn, father costume/axis | Father design sheet; shot-01 end frame; father eyeline and blocking; camera/rack-focus capability | BLOCKED |
| SH-003 / 8–10 s | [05-shot-03-mountain-journey](../../../prompts/pilots/zal-simurgh/05-shot-03-mountain-journey.md) | Father carries protected infant through mountain pass | Preserve carry pose, wrap, travel direction; establish Alborz geography | Father/carry reference; route/landmark layout; crane move specification; weather continuity | BLOCKED |
| SH-004 / 7–9 s | [06-shot-04-alone](../../../prompts/pilots/zal-simurgh/06-shot-04-alone.md) | Wrapped infant rests safely on sheltered ledge | Establish ledge/nest location and infant placement; no harm | Approved ledge/nest design; exact handoff from SH-003; infant pose/contact; wind/snow intensity | BLOCKED |
| SH-005 / 9–11 s | [07-shot-05-simurgh-arrives](../../../prompts/pilots/zal-simurgh/07-shot-05-simurgh-arrives.md) | Simurgh descends and notices the infant | Same ledge/weather; Simurgh design, approach direction and scale | Approved Simurgh sheet/version; wing anatomy views; entry direction; scale anchor; shadow timing | BLOCKED |
| SH-006 / 8–10 s | [08-shot-06-rescue](../../../prompts/pilots/zal-simurgh/08-shot-06-rescue.md) | Simurgh gently lifts and securely supports Zal | Exact SH-005 bird design/position; infant wrap/contact; upward motion | Contact pose/reference; wing/body interaction; safe support keyframes; lift speed and camera follow | BLOCKED |
| SH-007 / 9–11 s | [09-shot-07-growing-up](../../../prompts/pilots/zal-simurgh/09-shot-07-growing-up.md) | Continuous ledge-to-nest flight, supported placement, then seasonal growth montage | ENV-ALBORZ bridge into ENV-NEST; ZAL-NB and PROP-WRAP retained through placement; wrap absent only after explicit time jump; CHAR-SIMURGH remains consistent | Approved young-Zal/nest/ledge references; route geometry and flight continuity; number/order of age states; seasonal beats; transition style and cut points | BLOCKED |
| SH-008 / 8–10 s | [10-shot-08-belonging](../../../prompts/pilots/zal-simurgh/10-shot-08-belonging.md) | Young Zal and Simurgh share sunrise tableau | Match SH-007 nest, young-Zal and Simurgh; preserve subtitle-safe space | Exact final character/environment reference versions; sunrise direction; pullback path; subtitle safe-area specification | BLOCKED |

## 4. Shared technical fields — unresolved

- Provider, connected account plan and exact tool/model: NOT SELECTED / NOT VERIFIED.
- Tool schema mapping for image/video references, duration, aspect ratio, resolution, frame rate, camera controls, seed/consistency, negative prompts and export: UNKNOWN.
- Free entitlement and exact USD cost for every asset/job: UNKNOWN; no general free route verified.
- Retry, failed-job, extension, upscale and regeneration charges: UNKNOWN.
- Watermark, download, output retention and export restrictions: UNKNOWN.
- Provider commercial-use terms and model-specific terms: NOT REVERIFIED.
- Third-party input/reference rights: test-only assets are excluded from final artwork; original final designs still need provenance records.
- Full multi-shot cloud assembly with narration, captions and localization: NOT VERIFIED.
- Required frame rate, resolution, codec, bitrate, audio sample rate and delivery loudness: OWNER/EDITOR INPUT REQUIRED.
- Subtitle safe area, max line length, reading-speed target and platform-specific export profile: OWNER/EDITOR INPUT REQUIRED.

## 5. Cost and rights gate

| Gate | Current state | Required evidence to unblock |
|---|---|---|
| USD 0 account entitlement | BLOCKED | Live account-specific free allowance sufficient for all jobs and retries |
| Exact worst-case batch cost | BLOCKED | Itemized model/tool/export/retry quotes; total must be USD 0 |
| Commercial use | BLOCKED | Current provider and model terms plus input-rights review |
| Watermark/export | BLOCKED | Verified output restrictions and downloadable final format |
| Reference/input rights | BLOCKED | Original final references or individually cleared inputs; test references excluded |
| Multi-shot cloud assembly | BLOCKED | Demonstrated full timeline with all required tracks and final export capability |
| Owner batch approval | NOT GRANTED | Explicit approval of this exact manifest version and job list |

## 6. Review and recovery policy

- Do not submit any job from this document.
- A missing provider field is not a default; it is UNKNOWN/BLOCKED.
- Do not retry a job until the failure class, retry cost and duplicate-job behaviour are known.
- A character/environment reference change requires impact review of every dependent shot.
- A failed continuity-critical shot blocks downstream assembly; do not silently substitute an unreviewed output.
- Record each actual output as a new asset with provider/model, job ID, settings, cost, parent assets, terms and review result.
- Any provider, model, settings, shot count, retry policy, cost, rights or export change creates a new manifest version and invalidates prior approval.

## 7. Approval record

- Manifest version reviewed: NONE
- Owner decision: PENDING
- Approved provider/model/settings: NONE
- Approved maximum cost: USD 0 (project constraint; not a generation authorization)
- Approval date/reference: NONE

**Current result:** BLOCKED. This manifest advances planning only. No generation, audio synthesis, rendering, credit spend, trial activation, upload or publishing is authorized.
