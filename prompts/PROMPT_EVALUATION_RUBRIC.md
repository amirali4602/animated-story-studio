# Prompt Evaluation Rubric

**Version:** 1.0  
**Status:** Evaluation framework; no generation implied.

Score each criterion from 1 (poor) to 5 (excellent). If a criterion cannot be observed from the supplied output, mark N/A rather than guessing.

| Criterion | What to inspect |
|---|---|
| Story fidelity | Does the output depict the requested beat without adding or omitting key facts? |
| Character identity | Are silhouette, face, proportions, costume and identifiers stable? |
| Style fidelity | Does it match the chosen style prompt's actual visual properties? |
| Composition | Is the focal action readable, well-framed and suitable for mobile viewing? |
| Continuity | Do geography, lighting, props, screen direction and time match adjacent shots? |
| Motion suitability | Is the action physically understandable and feasible for the intended medium? |
| Artifact control | Are there morphs, flicker, extra limbs, text artifacts or broken contacts? |
| Controllability | Did the prompt produce the requested camera, pose, palette and staging? |
| Originality / rights | Does it avoid copying protected designs and preserve source/asset provenance? |

## Decision rules
- **Accept:** no blocker; average of observable scores is at least 4; story, identity and rights criteria are not below 4.
- **Revise:** no rights/safety blocker, but one or more controllable issues need a targeted prompt change.
- **Reject:** story meaning is wrong, identity fails, unsafe content appears, or rights/provenance is unclear.
- Do not compare scores across different models, shot difficulty or materially different prompts without noting the confounders.
- A still-image score does not validate animation, temporal consistency, audio sync or final export.
- A generation result is not production-approved until an owner review is recorded.

## Text-only workflow evaluation
Before any model evaluation, desk-review each prompt/workflow for:
- Input completeness: every placeholder is defined or explicitly inherited.
- Canon discipline: facts, proposals and unknowns are separated.
- Output testability: a reviewer can check every requested deliverable.
- Style differentiation: style-specific visual language is materially distinct, not only a renamed heading or palette.
- Medium correctness: 2D layer/pose direction is not confused with 3D geometry/rig direction.
- Motion clarity: one primary action has a readable start, middle and end.
- Continuity: character, prop, geography, screen direction and lighting invariants are explicit.
- Rights/safety: references, likeness, protected IP and provenance are addressed.
- Provider neutrality: no unsupported model features or parameters are assumed.
- Cost/approval gate: no generation, paid credits, trial or publishing is implied.

Score each item 1–5 or N/A with a short evidence note. A prompt with a missing required input, unsafe rights assumption or false provider capability cannot be accepted regardless of average score.
