# 3D Style Prompt — Minimal Stylized Stick Figure

**ID:** STYLE-3D-STICK-01  
**Version:** 1.1  
**Task:** Simple rigged 3D characters for action and comedy.

## Inputs
- [RIG_DESCRIPTION]
- [DISTINCTIVE_MARKS]
- [POSE]
- [ENVIRONMENT]
- [CAMERA]
- [ASPECT_RATIO]

## Prompt
Create a minimal 3D character with a clean, repeatable rig made from simple connected forms. Preserve joint locations, limb lengths, head scale and identifying marks across every pose. Use strong pose design, clear contact points and readable negative space. Materials should be matte and uncluttered; environment detail should be added only when it clarifies scale or action. Keep motion physically understandable with anticipation, balance and follow-through. Compose for [ASPECT_RATIO].

## Avoid
Avoid changing rig topology, disconnected joints, rubbery deformation, visual clutter, copied existing characters and accidental text.

## Review
Check joint continuity, balance, contact, silhouette and whether the character remains identifiable from multiple angles.

## Output contract
Return one original minimal 3D character frame or one clearly bounded shot in [ASPECT_RATIO]. Keep connected simple forms, joint proportions, balance and negative space readable. Do not imply a downloadable rig, topology or deterministic keyframe control unless the selected tool supports it. Define motion separately.
