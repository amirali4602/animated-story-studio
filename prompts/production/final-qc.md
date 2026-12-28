# Production Prompt — Final Episode Quality Control

**ID:** PROD-FINAL-QC-01  
**Version:** 1.0

Review the assembled episode [VIDEO / EDIT] against [SCRIPT], [SHOT LIST], [CONTINUITY BIBLE], [AUDIO PLAN] and target platform specifications.

Check:
- Runtime, frame size, aspect ratio, frame rate and export integrity.
- Story clarity, pacing, hook, emotional arc and ending.
- Shot order, transitions and continuity.
- Audio/video synchronization, narration clarity, music/SFX balance and silence.
- Subtitle timing, spelling, reading speed, Persian RTL and language accuracy.
- Black frames, glitches, frozen frames, flicker, artifacts and abrupt audio cuts.
- Safe margins, platform UI overlap and thumbnail frame.
- Rights/provenance, AI disclosures and audience classification.

Return a blocker-first report with timestamps and accept / revise / reject. Do not infer platform compliance without current official requirements.

## Required inputs and output contract
Inputs: [FINAL_ASSEMBLY], [APPROVED_SCRIPT], [SHOT_LIST], [CONTINUITY_BIBLES], [AUDIO_PLAN], [SUBTITLE_FILES], [DELIVERY_SPEC], [RIGHTS_REGISTER].
Return a blocker-first report with timestamp, category, expected condition, observed condition, severity, evidence and repair action. Separate technical validation from subjective editorial judgement. Verify all language versions independently. If a property cannot be inspected from supplied evidence, mark UNKNOWN. Do not claim platform compliance without current official rules and account-specific evidence.
