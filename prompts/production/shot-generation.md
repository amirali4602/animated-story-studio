# Production Prompt — Shot Generation Brief

**ID:** PROD-SHOT-01  
**Version:** 1.0

Generate one original shot only: [SHOT_ID / STORY_BEAT].

Inputs: [CHARACTER_REFERENCE], [ENVIRONMENT_REFERENCE], [PREVIOUS_SHOT_CONTEXT], [ACTION], [CAMERA], [LIGHTING], [STYLE_PROMPT], [DURATION], [ASPECT_RATIO].

Preserve all approved character identifiers, costumes, prop states, environment geography, screen direction and time-of-day continuity. Start with a readable composition; use one primary action and one controlled camera idea. Describe motion as a clear beginning, middle and end. Avoid simultaneous unrelated actions, new characters, text, logos, morphing identities and impossible contact.

Return the shot, not a montage, unless multi-shot generation is explicitly requested and the connected model schema supports it. Provider-specific options must be supplied separately after checking the live model schema.

## Required inputs and output contract
Inputs: [APPROVED_SHOT_PACKAGE], [CHARACTER_BIBLE], [ENVIRONMENT_BIBLE], [PREVIOUS_SHOT_STATE], [NEXT_SHOT_HANDOFF], [STYLE_PROMPT], [TARGET_RUNTIME], [ASPECT_RATIO], [REFERENCE_RIGHTS].
Return one provider-neutral shot prompt plus a compact negative-constraint list and reviewer checklist. State the starting composition, one primary action, ending state, camera choice, continuity invariants and intentional audio/silence. Do not assume multi-reference, negative-prompt, audio or camera-control support; leave provider settings to the adapter. Planning only; no job submission is implied.
