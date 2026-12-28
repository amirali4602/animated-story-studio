# Workflow Prompt — Master Creative Brief

**ID:** FLOW-BRIEF-01  
**Version:** 1.0  
**Medium:** Provider-neutral story and visual pre-production

## Required inputs
- [PROJECT_AND_EPISODE]
- [SOURCE_STORY_OR_APPROVED_SCRIPT]
- [CANON_FACTS_AND_PROHIBITED_CHANGES]
- [AUDIENCE_AND_TONE]
- [PLATFORM_AND_DELIVERY_FORMAT]
- [TARGET_RUNTIME]
- [ASPECT_RATIO_AND_SAFE_AREA]
- [PRIMARY_STYLE_PROMPT]
- [CHARACTER_AND_ENVIRONMENT_REFERENCES]
- [ASSET_PROVENANCE_AND_RIGHTS]
- [LANGUAGES]
- [OWNER_APPROVALS_AND_OPEN_GATES]

## Prompt
Create a single source-of-truth creative brief for [PROJECT_AND_EPISODE] using only the supplied material. Preserve the approved story and distinguish confirmed canon, supplied evidence, creative proposals and unresolved questions. Do not silently fill missing facts. Use explicit `[OWNER INPUT REQUIRED: ...]` markers where decisions are needed.

Define the audience and tone, story promise, emotional arc, runtime, platform format, aspect ratio, mobile-safe composition, visual style, character identity invariants, environment rules, recurring props, language versions and asset provenance. State what must remain identical across shots and what may vary. Record prohibited content, visual motifs and unsupported assumptions.

Separate creative direction from delivery parameters. Do not invent a provider, model, resolution, frame rate, duration limit, cost, commercial right or tool capability. Keep model-specific settings for a later adapter step after live schema and account entitlement checks.

## Required output
1. One-paragraph creative north star.
2. Canon / proposal / unknowns table.
3. Audience, tone and story promise.
4. Character, environment, prop and palette invariants.
5. Platform, runtime, aspect ratio and safe-area brief.
6. Language and localization requirements.
7. Asset/provenance register with rights status and evidence links.
8. Risks, owner decisions and production gates.
9. A concise reusable master prompt paragraph.

## Failure conditions
Reject any output that invents canon, treats a reference asset as cleared without evidence, copies a protected character or artist, or implies that this brief authorizes generation, spending or publishing.
