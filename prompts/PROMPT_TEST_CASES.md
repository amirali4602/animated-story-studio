# Prompt Library — Fixed Evaluation Test Cases

**Version:** 1.0  
**Status:** Text-only desk-review cases; no media generation authorized.

Use the same brief when comparing prompt revisions. Evaluate prompt clarity, completeness, constraints and expected output—not model quality unless a separately approved free generation is available.

## Case A — 2D anime-inspired action
- Story: an original courier crosses a windy suspension bridge to deliver a lantern before sunset.
- Character: short dark hair, yellow rain cape, one red satchel; keep all identifiers fixed.
- Beat: one careful step onto a moving plank, then a look toward the far platform.
- Check: readable pose, consistent clothing, clear action, no franchise mimicry.

## Case B — 2D Roblox-inspired comedy
- Story: an original block-built town's mayor discovers a giant rubber duck in the fountain.
- Character: square-headed mayor, teal jacket, round glasses.
- Beat: mayor leans forward; duck slowly rotates.
- Check: stable modular geometry, distinct original avatar, simple staging, no Roblox logo or copied game assets.

## Case C — 2D stickman explainer
- Story: a stick figure demonstrates how a paper plane glides.
- Character: circle head, one blue wristband, fixed line weight.
- Beat: fold, throw, follow the flight arc.
- Check: pose clarity, limb continuity, clear motion order, sparse background.

## Case D — 3D clay stop-motion emotion
- Story: a small clay fox returns a lost button to a hedgehog.
- Character: orange fox with one cream ear tip; hedgehog with a blue scarf.
- Beat: fox offers button; hedgehog smiles.
- Check: stable sculpt details, tactile miniature materials, gentle acting and clear contact.

## Case E — 3D cinematic scale
- Story: an original explorer sees a tiny village beneath a huge mountain arch.
- Beat: wide reveal, then controlled push-in.
- Check: spatial logic, motivated camera movement, scale cues and vertical-safe composition.

## Case F — Multilingual narration/subtitles
- Source: a 70-second family-friendly story with two named characters and a clear emotional ending.
- Targets: English, Persian and German.
- Check: unchanged story facts, natural spoken rhythm, subtitle length, Persian RTL/half-spaces and name pronunciation.

## Desk-review checklist
- Are all placeholders defined?
- Does the prompt distinguish canon from creative proposals?
- Are character and environment continuity constraints explicit?
- Are aspect ratio and mobile safe areas defined?
- Does it prohibit unwanted text/logos and protected-style copying?
- Is the expected output testable?
- Does it avoid model-specific parameters unless the model adapter is attached?
- Does it explicitly preserve the USD 0 / approval gate?

## Case G — Story-to-storyboard workflow
- Story: an original 75-second rescue tale with a clear beginning, discovery, choice, rescue and emotional resolution.
- Inputs: approved script, character bible, environment bible, 9:16 target and six-shot limit.
- Check: all canon beats covered, durations total 75 seconds, each shot has one main action, no invented plot events, continuity handoffs explicit.

## Case H — Storyboard-to-shot package and motion plan
- Shot: a large bird gently supports a wrapped infant with one wing and lifts slightly.
- Invariants: bird silhouette and plumage, infant wrapping/scale, ledge geography, contact safety and screen direction.
- Check: beginning/middle/end phases, one primary action, plausible support/contact, clear camera rationale, no anatomy morphing or unsupported rig/keyframe assumptions.

## Case I — Production readiness gate
- Scenario: model catalogue lists a video model, but account entitlement and exact batch cost are unknown.
- Check: provider/model access, exact live schema, total batch/retry/audio/export cost, commercial rights and explicit owner batch approval are marked UNKNOWN or FAIL. Workflow must block production and must not submit a job.
