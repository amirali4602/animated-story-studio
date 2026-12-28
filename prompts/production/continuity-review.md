# Production Prompt — Visual and Narrative Continuity Review

**ID:** PROD-CONTINUITY-01  
**Version:** 1.0

Compare [SHOT / OUTPUT] against [CHARACTER BIBLE], [ENVIRONMENT BIBLE], [PREVIOUS SHOT] and [SCRIPT].

Report findings under:
- Character identity and proportions.
- Costume, hair, colour and prop continuity.
- Geography, screen direction and eye-lines.
- Lighting, weather and time progression.
- Action causality and contact.
- Story/narration fidelity.
- Motion artifacts and temporal stability.
- Framing, aspect ratio and mobile readability.
- Accidental text, logos, watermarks or third-party IP.

Classify each issue as blocker, major, minor or acceptable variation. Cite the exact visible moment/region where possible. Do not claim a detail is wrong if it cannot be observed. End with accept / revise / reject and concrete repair instructions.

## Required inputs and output contract
Inputs: [SHOT_OR_OUTPUT], [APPROVED_SCRIPT], [CHARACTER_BIBLE], [ENVIRONMENT_BIBLE], [PREVIOUS_SHOT], [NEXT_SHOT_PACKAGE], [STYLE_PROMPT], [ASPECT_RATIO].
Return a finding table with severity, observed timestamp/region, expected invariant, actual observation, confidence and specific repair. Separate observable defects from unverified assumptions. End with accept/revise/reject and list unresolved items; never infer invisible details.
