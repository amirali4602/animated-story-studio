# Workflow Prompt — Approved Story to Storyboard

**ID:** FLOW-STORYBOARD-01  
**Version:** 1.0  
**Medium:** 2D and 3D pre-production

## Inputs
- [APPROVED_SCRIPT_OR_STORY]
- [MASTER_CREATIVE_BRIEF]
- [TARGET_RUNTIME]
- [PLATFORM_AND_ASPECT_RATIO]
- [PRIMARY_STYLE]
- [CHARACTER_AND_ENVIRONMENT_BIBLES]
- [NARRATION_OR_DIALOGUE]
- [LANGUAGES]
- [CONTENT_AND_RIGHTS_CONSTRAINTS]

## Prompt
Convert the approved story into a storyboard plan without changing its canon. First identify the opening hook, setup, turning points, emotional progression, climax and ending. Map every required story fact to at least one beat. Mark optional visual metaphors as proposals.

Create a beat map with purpose and estimated duration, then a shot list whose durations sum to [TARGET_RUNTIME] within a clearly stated tolerance. Each shot must have one primary dramatic purpose and a simple, filmable action. Avoid packing unrelated actions into one shot. Use establishing shots only when they orient the audience or establish scale. Preserve cause and effect, screen direction, geography and emotional transitions.

For every shot provide:
- Stable shot ID and story beat.
- In/out purpose and target duration.
- Subject, starting state, primary action and ending state.
- Shot size, angle, composition and camera movement (or locked camera).
- Foreground, midground and background.
- Lighting, palette and time-of-day.
- Character/prop/environment references required.
- Narration/dialogue line and audio cue, or intentional silence.
- Transition and continuity handoff to the next shot.
- Risks, ambiguity and mobile-safe placement.

Include a runtime sum, a story-coverage matrix, and a continuity pass. Do not add dialogue, characters, plot events or historical claims without labelling them as owner-review proposals. Keep subtitles and UI overlays out of generated artwork unless expressly required.

## Output validation
- Shot durations add up to the target runtime.
- Every canon-critical beat is represented.
- Each shot has one primary action and a clear start/end state.
- Camera and screen direction are understandable.
- No missing rights or reference provenance is hidden.
- Unresolved creative decisions are explicitly listed.
- No provider-specific parameters or generation authorization are included.
