# 2D Style Prompt — Expressive Stick-Figure Animation

**ID:** STYLE-2D-STICK-01  
**Version:** 1.1  
**Task:** Minimalist action, comedy and explainer storytelling.

## Inputs
- [CHARACTER_MARKS]
- [POSE_OR_ACTION]
- [SETTING]
- [TIMING]
- [LINE_WEIGHT]
- [ASPECT_RATIO]

## Prompt
Create a deliberately minimal 2D scene built from expressive lines, simple geometric heads and highly readable poses. Every character should be recognizable through a small number of stable distinguishing marks, proportions or accessories. Prioritize silhouette, gesture, anticipation, follow-through and clear staging. Use sparse backgrounds only where they clarify location or the joke/action. Keep line weight consistent and use motion arcs or impact accents sparingly to support the action. Compose for [ASPECT_RATIO] with generous negative space.

## Avoid
Avoid accidental changes to limb count or joint placement, overcomplicated detail, confusing overlaps, decorative effects that obscure the pose, copied existing stick-figure characters and text unless requested.

## Review
Check that the action is understandable in silhouette alone and that character identity survives pose changes.

## Output contract
Return one minimal 2D frame or one clearly bounded action shot in [ASPECT_RATIO]. The pose and action must remain understandable in silhouette, with stable character marks and line weight. Define timing separately from this visual style prompt; do not assume editable vector layers or deterministic keyframes.
