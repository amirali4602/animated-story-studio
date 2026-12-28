# Workflow Prompt — Storyboard to Shot Packages

**ID:** FLOW-SHOT-PACKAGE-01  
**Version:** 1.0  
**Medium:** One-shot-at-a-time 2D or 3D production planning

## Inputs
- [APPROVED_MASTER_CREATIVE_BRIEF]
- [APPROVED_STORYBOARD]
- [SHOT_ID]
- [CHARACTER_BIBLE]
- [ENVIRONMENT_AND_PROP_BIBLE]
- [PREVIOUS_SHOT_PACKAGE_OR_CONTINUITY_FRAME]
- [NEXT_SHOT_HANDOFF]
- [PRIMARY_STYLE_PROMPT]
- [LANGUAGE_AND_AUDIO_PLAN]
- [REFERENCE_ASSET_RIGHTS_REGISTER]

## Prompt
Build a self-contained production package for [SHOT_ID] only. Use the storyboard as the source of truth. Do not alter the beat or introduce new story facts. If any input is absent or contradictory, stop and list the exact owner decision needed.

Return:
1. Story purpose and audience takeaway.
2. Exact shot duration target and aspect ratio inherited from the approved brief.
3. Starting composition and character/prop state.
4. One primary action, broken into observable beginning, middle and ending phases.
5. Character identity, costume, prop and environment invariants.
6. Screen direction, eye-lines, geography and previous/next shot handoffs.
7. Framing, camera angle, camera movement or locked-camera rationale.
8. Lighting, palette, depth planes and style-specific material/line treatment.
9. Narration/dialogue timing, sound cue and intentional-silence notes.
10. Reference list with provenance and rights status.
11. Negative constraints tied to likely failure modes.
12. A concise provider-neutral shot prompt and a separate review checklist.

Keep creative prompt language separate from model-specific parameters. Do not assume the provider accepts multiple references, start/end frames, camera controls, negative prompts, audio, duration or aspect-ratio settings. Those require live schema verification by an adapter. Do not request or submit a generation.

## Shot acceptance
A reviewer must be able to verify the intended action, character identity, continuity, composition, rights status and output format from this package alone.
