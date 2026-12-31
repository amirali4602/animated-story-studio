# Shot Continuity Ledger

**Template version:** 1.0  
**Status:** Planning record; not evidence that media has been generated or approved.

## How to use
Create one ledger per episode. Keep stable IDs across script, storyboard, shot packages, assets, narration and subtitle cues. Record approved canon separately from proposals and unknowns. Update the ledger after every reviewed output; never silently overwrite an approved invariant.

## Episode header
- Episode ID: [EPISODE_ID]
- Approved script/version: [SCRIPT_ID_AND_VERSION]
- Master brief: [BRIEF_ID_AND_VERSION]
- Runtime / aspect ratio: [TARGET_RUNTIME] / [ASPECT_RATIO]
- Style prompt/version: [STYLE_ID_AND_VERSION]
- Language tracks: [LANGUAGES]
- Ledger owner / last updated: [OWNER] / [DATE]
- Current approval state: [PLANNING | BATCH_APPROVED | REVIEW | LOCKED]

## Canonical entity register

| Entity ID | Type | Canonical description / invariants | Allowed evolution | Forbidden drift | Source / approval |
|---|---|---|---|---|---|
| [CHAR-001] | Character | [SILHOUETTE, AGE, FACE, HAIR, COSTUME, SCALE] | [AGE/STATE CHANGE] | [IDENTITY BREAKS] | [BIBLE + VERSION] |
| [ENV-001] | Environment | [GEOGRAPHY, MATERIALS, LANDMARKS, PALETTE] | [WEATHER/TIME] | [IMPOSSIBLE GEOGRAPHY] | [BIBLE + VERSION] |
| [PROP-001] | Prop | [SHAPE, COLOR, OWNER, STATE] | [STATE TRANSITION] | [DISAPPEARANCE/TELEPORT] | [PROP BIBLE] |

Add rows as needed. IDs are permanent; do not recycle retired IDs.

## Shot ledger

Duplicate this row for every shot. Times are episode-relative, half-open intervals [in, out).

| Shot ID | In–out / duration | Beat / primary action | Start state | End state | Character & prop state | Geography / screen direction | Camera / framing | Light / weather / time | Audio / narration cue IDs | Incoming handoff | Outgoing handoff | Asset IDs / versions | Review status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [SH-001] | [00:00–00:08 / 8s] | [ONE ACTION] | [STATE] | [STATE] | [ENTITY IDS + STATE] | [LANDMARKS, AXIS, EYELINE] | [FRAMING/MOVE] | [STATE] | [AUD-001] | [PREVIOUS] | [NEXT] | [AST-001] | [PLANNED] |

## Continuity invariants and transitions

For each adjacent shot pair, record:
- Spatial bridge: where each entity exits/enters; screen direction and 180-degree axis decision.
- State bridge: exact pose, gaze, hand/wing occupancy, prop ownership and contact state at cut.
- Time bridge: continuous time, elapsed time, season change or deliberate discontinuity.
- Light bridge: key direction, color temperature, exposure and weather transition.
- Audio bridge: narration phrase, ambience/music carry, silence or intentional hard cut.
- Match strategy: action match, eyeline, shape/color, sound bridge, establishing reset or intentional contrast.
- Exceptions: approved discontinuities and owner approval reference.

| Pair | Spatial | State / props | Time / light | Audio | Match strategy | Approved exception |
|---|---|---|---|---|---|---|
| [SH-001 → SH-002] | [DETAIL] | [DETAIL] | [DETAIL] | [DETAIL] | [DETAIL] | [NONE / REF] |

## Change log

| Date | Entity / shot | Previous value | New value | Reason / evidence | Impacted shots/assets/languages | Approval |
|---|---|---|---|---|---|---|
| [DATE] | [ID] | [OLD] | [NEW] | [WHY] | [IDS] | [OWNER / PENDING] |

## Review checklist
- [ ] Stable IDs resolve across all linked documents.
- [ ] Every shot has one primary action and explicit start/end states.
- [ ] Character, prop and environment invariants are checked against approved bibles.
- [ ] Geography, screen direction, eyelines and contact survive every cut.
- [ ] Time, season, lighting and weather transitions are intentional.
- [ ] Narration/audio cue IDs and language variants resolve.
- [ ] Asset versions and rights/provenance records resolve.
- [ ] Proposed/unknown details are not presented as approved canon.
- [ ] Any continuity exception has an owner decision.
- [ ] Visual review is based on observed output; unobservable details are N/A, not assumed.

**Release rule:** A ledger marked complete is a planning/traceability artifact, not proof of visual continuity. Final continuity acceptance requires review of actual rendered media and a separate owner decision.
