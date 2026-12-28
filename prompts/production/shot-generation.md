# Production Prompt — Shot Generation Brief

**ID:** PROD-SHOT-01  
**Version:** 1.0

Generate one original shot only: [SHOT_ID / STORY_BEAT].

Inputs: [CHARACTER_REFERENCE], [ENVIRONMENT_REFERENCE], [PREVIOUS_SHOT_CONTEXT], [ACTION], [CAMERA], [LIGHTING], [STYLE_PROMPT], [DURATION], [ASPECT_RATIO].

Preserve all approved character identifiers, costumes, prop states, environment geography, screen direction and time-of-day continuity. Start with a readable composition; use one primary action and one controlled camera idea. Describe motion as a clear beginning, middle and end. Avoid simultaneous unrelated actions, new characters, text, logos, morphing identities and impossible contact.

Return the shot, not a montage, unless multi-shot generation is explicitly requested and the connected model schema supports it. Provider-specific options must be supplied separately after checking the live model schema.
