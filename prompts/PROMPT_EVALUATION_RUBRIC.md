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
