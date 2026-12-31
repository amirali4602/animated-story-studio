# Reusable Story-to-Shot Workflows

These provider-neutral workflows turn an approved story into production-ready shot briefs. They are text planning tools, not generation requests.

## Workflow order
1. [Master creative brief](master-creative-brief.md) — establish canon, audience, format, style and rights.
2. [Story to storyboard](story-to-storyboard.md) — translate the approved story into a timed beat map and shot list.
3. [Storyboard to shot package](storyboard-to-shot-package.md) — produce one self-contained package per shot.
4. [Animation blocking and motion plan](animation-blocking-motion-plan.md) — specify readable action phases and continuity for 2D or 3D.
5. [Production readiness checklist](production-readiness-checklist.md) — check creative, technical, rights and cost gates before any separately authorized production.

Do not skip missing inputs. Mark them as `[OWNER INPUT REQUIRED: ...]`; never invent story canon, provider capabilities, prices, rights or output settings.


## Narration and subtitle timing
- `narration-subtitle-timing.md` — creates shot-aligned narration cues, EN/FA/DE adaptation and subtitle timing, Persian RTL/bidi checks, and SRT/WebVTT drafts. It is text-only planning and does not authorize audio generation.
- Reusable tracking templates: `../../production/templates/SHOT_CONTINUITY_LEDGER.md` and `../../production/templates/ASSET_PROVENANCE_REGISTER.md`.
- Zal/Simurgh planning seed: `../../stories/pilots/zal-simurgh/EPISODE_001_CONTINUITY.md`.


## Episode-specific traceability examples
- [Zal/Simurgh continuity seed](../../stories/pilots/zal-simurgh/EPISODE_001_CONTINUITY.md)
- [EN/FA/DE narration and subtitle timing draft](../../stories/pilots/zal-simurgh/EPISODE_001_NARRATION_TIMING.md)
- [Audio cue sheet](../../stories/pilots/zal-simurgh/EPISODE_001_AUDIO_CUE_SHEET.md) — planning only; no audio sources generated or cleared.
- [Initial asset register](../../stories/pilots/zal-simurgh/EPISODE_001_ASSET_REGISTER.md) — records known proof-of-concept lineage and clearly marks test-only assets.


## Cloud production preflight
- `cloud-production-batch-manifest.md` — converts approved shot packages into a dependency-aware, provider-neutral batch manifest with exact-schema mapping, retry/cost/rights/export gates and version-specific owner approval. Planning only; never submits jobs.


## Applied episode manifest
- [Zal/Simurgh Episode 001 cloud batch manifest](../../stories/pilots/zal-simurgh/EPISODE_001_BATCH_MANIFEST.md) — applies the workflow to all eight shot prompts and lists unresolved preflight fields. Current status is BLOCKED; no jobs are authorized.


## Self-contained shot package detailing
- [Shot-package detailing workflow](shot-package-detailing.md) defines the full per-shot output contract, state handoffs, camera/motion fields, continuity locks, pass criteria and fail-closed unresolved inputs.
- Applied to [Zal/Simurgh Episode 001](../../stories/pilots/zal-simurgh/EPISODE_001_SHOT_PACKAGES.md), linked to the [Zal](../pilots/zal-simurgh/13-zal-character-bible.md), [Simurgh](../pilots/zal-simurgh/14-simurgh-character-bible.md) and [environment](../pilots/zal-simurgh/15-environment-bible.md) bibles. All remain text-only planning artifacts.


## Shot package validation
- [Text-only shot package validation workflow](shot-package-validation.md) defines deterministic coverage, handoff, entity-resolution, safety and blocked-gate checks.
- Applied to [Episode 001 shot packages](../../stories/pilots/zal-simurgh/EPISODE_001_SHOT_PACKAGES.md). It is a document-level review only, not generated-media QA.
