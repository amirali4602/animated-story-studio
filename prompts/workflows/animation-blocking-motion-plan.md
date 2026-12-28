# Workflow Prompt — Animation Blocking and Motion Plan

**ID:** FLOW-MOTION-01  
**Version:** 1.0  
**Medium:** 2D and 3D motion pre-production

## Inputs
- [SHOT_PACKAGE]
- [CHARACTER_AND_PROP_INVARIANTS]
- [MEDIUM: 2D / 3D]
- [TARGET_DURATION]
- [CAMERA_PLAN]
- [PREVIOUS_AND_NEXT_SHOT_HANDOFF]
- [STYLE_PROMPT]

## Prompt
Describe the motion as a readable sequence, not as a list of vague adjectives. Preserve the approved action and the exact start/end states in [SHOT_PACKAGE]. Break the action into anticipation, primary action, follow-through and settle/hold where appropriate; omit phases that do not serve the action. Give each phase a relative timing share that sums to 100%, plus the emotional purpose and visible state change.

For 2D, specify key poses, silhouette changes, line/shape stability, layer order, parallax limits and any held frames as creative direction. For 3D, specify body balance, joint articulation, contact points, weight transfer, spatial path and camera-to-subject relationship. Do not imply editable rigs, geometry or deterministic keyframes unless the selected tool explicitly supports them.

Identify what remains fixed (identity, costume, props, geography, lighting direction) and what moves. Describe contact and physical cause/effect. Keep one dominant action and at most one subordinate motion. State whether the camera is locked, pans, tilts, tracks or pushes, and why. Avoid simultaneous camera and subject movements that make the action hard to read.

Provide a motion risk list: identity drift, limb/wing deformation, foot sliding, broken contact, flicker, jitter, unwanted morphing, scale changes, layer-order errors and motion blur that hides the pose. Include a frame-by-frame or phase-by-phase review plan appropriate to the supplied tool output, without inventing model parameters.

## Required output
- Motion phase table with relative timing percentages summing to 100%.
- Fixed invariants vs moving elements.
- Contact/physics and camera notes.
- Likely artifacts and targeted prevention language.
- Beginning/middle/end continuity check.
- Explicit unknowns and unsupported operations.

Do not generate, render, animate or spend credits. This is a planning prompt only.
