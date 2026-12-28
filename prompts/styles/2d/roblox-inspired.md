# 2D Style Prompt — Original Roblox-Inspired Story Animation

**ID:** STYLE-2D-ROBLOX-01  
**Version:** 1.1  
**Task:** 2D animation based on block-built game-world visual language.

## Inputs
- [ORIGINAL_AVATAR_DESIGN]
- [WORLD_RULES]
- [ACTION]
- [CAMERA]
- [PALETTE]
- [ASPECT_RATIO]

## Prompt
Design an original 2D animated scene using simplified geometric bodies, modular block-like architecture, bold readable props and playful game-world staging. Characters should have clear, repeatable construction: consistent head-to-body ratio, limb thickness, joint placement, accessory positions and colour blocks. Use perspective and layered parallax to make the world feel navigable while preserving the clarity of a game screenshot translated into animation. Stage the main action in the central safe area of [ASPECT_RATIO], with strong foreground/background separation and a clear visual objective.

## Avoid
Do not reproduce Roblox logos, branded UI, existing experiences, catalog avatars or another creator's exact character. Avoid accidental interface text, tiny unreadable detail, unstable block geometry, clipping and rapid camera movement.

## Review
Check modular geometry, avatar consistency, action legibility at mobile size and whether all props belong to the defined world.

## Output contract
Return one original 2D frame or one clearly bounded shot in [ASPECT_RATIO], with repeatable block-derived character geometry and a readable central action. This is a visual translation of modular game-world design, not an instruction to recreate Roblox assets or UI. Define motion separately; do not assume a provider can preserve geometry across frames.
