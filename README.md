# Animated Story Studio

A zero-budget-first multilingual studio for original animated stories for YouTube and Instagram, including Roblox storytelling. Supports 2D and 3D; anime-inspired, Roblox-inspired, stickman, cartoon, cinematic and clay/stop-motion directions. Output languages: English, Persian and German.

Start with [PROJECT_STATE](PROJECT_STATE.md), [roadmap](ROADMAP.md), [context](docs/PROJECT_CONTEXT.md), [workflow](docs/WORKFLOW.md), [research](docs/RESEARCH.md), [content policy](docs/CONTENT_POLICY.md), and [master prompt](prompts/MASTER_PROMPT.md).

Rules: budget USD 0 until explicitly changed; no invented tool capabilities, free credits, pricing, or copyright permissions; one reusable prompt per file; preserve research in GitHub; never claim completion without evidence. Sprint 1's commercially usable zero-cost MCP production gate remains blocked. Sprint 2 prompt-library foundations are merged; Sprint 3 continuity, localization and asset traceability work is in draft PR #5. Production stays blocked until a complete commercially usable zero-cost MCP generation route and multi-shot cloud assembly are verified.

## Prompt workflows
The provider-neutral story-to-shot workflow sequence is documented in [prompts/workflows/README.md](prompts/workflows/README.md). It covers master creative briefs, story-to-storyboard conversion, shot packages, motion blocking and production readiness. These are planning prompts only and do not authorize media generation or spending.


## Production traceability
Sprint 3 adds reusable planning templates for [shot continuity](production/templates/SHOT_CONTINUITY_LEDGER.md), [asset provenance and lineage](production/templates/ASSET_PROVENANCE_REGISTER.md), and the [Zal/Simurgh eight-shot continuity seed](stories/pilots/zal-simurgh/EPISODE_001_CONTINUITY.md). The [narration and subtitle timing workflow](prompts/workflows/narration-subtitle-timing.md) defines shot-aligned EN/FA/DE text timing and SRT/WebVTT draft outputs, including Persian RTL/bidi checks. These are text-only pre-production artifacts; they do not authorize generation, rendering or publishing.

The pilot also has an [episode-specific EN/FA/DE narration and subtitle timing draft](stories/pilots/zal-simurgh/EPISODE_001_NARRATION_TIMING.md), an [audio cue sheet](stories/pilots/zal-simurgh/EPISODE_001_AUDIO_CUE_SHEET.md), and an [initial asset register](stories/pilots/zal-simurgh/EPISODE_001_ASSET_REGISTER.md). These are planning/traceability records only, not recorded audio, cleared final assets or final subtitle QA.


The [cloud production batch manifest workflow](prompts/workflows/cloud-production-batch-manifest.md) defines a provider-neutral, fail-closed preflight for shot batches, provider schemas, retries, total cost, rights, export constraints and owner authorization. It is a planning document, not an executable job manifest.


The [Zal/Simurgh Episode 001 batch manifest](stories/pilots/zal-simurgh/EPISODE_001_BATCH_MANIFEST.md) applies this preflight to all eight pilot shots. It records dependencies and missing inputs while explicitly blocking all generation until cost, rights, provider schema, export and assembly gates pass.


## Character and shot design system
The pilot now has separate text-only [Zal](prompts/pilots/zal-simurgh/13-zal-character-bible.md), [Simurgh](prompts/pilots/zal-simurgh/14-simurgh-character-bible.md) and [environment](prompts/pilots/zal-simurgh/15-environment-bible.md) bibles. These are proposed design canon, not generated or owner-approved reference sheets. The reusable [shot-package detailing workflow](prompts/workflows/shot-package-detailing.md) is applied in the [eight-shot Episode 001 package](stories/pilots/zal-simurgh/EPISODE_001_SHOT_PACKAGES.md), with explicit states, action phases, continuity locks, pass criteria and blocked inputs.


### Pilot design references and editorial validation
The pilot now includes proposed text-only [father](prompts/pilots/zal-simurgh/16-father-character-bible.md) and [infant-wrap](prompts/pilots/zal-simurgh/17-infant-wrap-prop-bible.md) specifications. The eight shot packages have explicit entity/version references and clarified infant-support and ledge-to-nest handoffs. Use the [text-only shot package validation workflow](prompts/workflows/shot-package-validation.md) for document-level checks; all 14 planning cases have been reviewed and recorded as passing. The continuity ledger maps every shot-package entity/version and all eight narration cues to their shots. This does not constitute generated-media QA. All design references remain unapproved and all shots remain blocked.
