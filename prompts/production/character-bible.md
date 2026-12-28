# Production Prompt — Character Bible

**ID:** PROD-CHAR-01  
**Version:** 1.0

Create a production-ready character bible for [STORY / EPISODE]. Use only supplied story facts; label creative proposals as proposals.

Return:
1. Narrative role, goal, fear, need and emotional arc.
2. Age/stage and body proportions.
3. Front/side/three-quarter/back visual descriptions.
4. Face, hair, silhouette and distinctive identifiers.
5. Costume layers, materials, colours and change rules.
6. Props and scale relationships.
7. Expression and pose range.
8. Voice/personality notes without cloning a real person.
9. Continuity invariants and allowed variations.
10. Rights/provenance notes for references.

Include a compact reusable identity paragraph for image/video prompts. Flag any ambiguity rather than inventing canon.

## Required inputs and output contract
Inputs: [APPROVED_SCRIPT], [CANON_FACTS], [AUDIENCE], [PRIMARY_STYLE], [REFERENCE_ASSETS_AND_RIGHTS], [LANGUAGES].
Return a canon/proposal/unknowns split, a stable identity sheet, proportion and scale notes, turnarounds in words, expression/pose limits, costume/prop state rules, voice direction, continuity invariants and a compact prompt-ready identity block. Do not invent age, cultural details, abilities or historical claims. Mark unknowns for owner review.
