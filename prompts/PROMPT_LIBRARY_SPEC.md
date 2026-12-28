# Prompt Library Specification

**Version:** 1.0  
**Status:** Sprint 2 foundation  
**Applies to:** Original 2D and 3D animation for YouTube and Instagram

## Design goals
- Compose a production prompt from independent modules: master brief, visual style, dimension/medium, task, character/environment continuity, shot instructions and language/localization.
- Keep each reusable prompt in its own Markdown file.
- Describe visual properties rather than naming a living artist or asking for a protected franchise imitation.
- Use placeholders in square brackets; never silently invent missing story facts.
- Keep text out of generated artwork unless the task explicitly requires typography.
- Treat prompt text as creative direction, not evidence that a provider supports the requested operation.
- Keep provider-specific parameter syntax outside provider-neutral prompts; record exact model/tool settings in a production run record.

## Required prompt metadata
Each prompt file should include:
- Stable prompt ID and version.
- Intended task and supported medium.
- Required inputs and replaceable placeholders.
- Prompt body.
- Negative constraints / failure conditions.
- Expected output and review checklist.
- Change notes when materially revised.

## Composition order
1. Master prompt.
2. Story/episode brief and rights constraints.
3. One visual style prompt from the 2D or 3D directory.
4. Task prompt from the production directory.
5. Character, environment, prop and shot-specific reference prompts.
6. Localization prompt from the localization directory where needed.
7. Provider adapter only after the actual connected model schema is inspected.

## Versioning and evaluation
- Change the version when prompt intent, structure or constraints change materially.
- Keep approved pilot prompts separate from generic style templates.
- Evaluate with the same test brief across candidates; do not compare different stories or shot difficulty.
- Score story fidelity, silhouette/readability, style consistency, continuity, composition, motion suitability, artifact rate and controllability.
- A prompt is not marked production-approved merely because it produces an attractive still image.
- Record model, date, exact prompt version, parameters, job ID, output reference, cost source and reviewer decision in a run log.
- No generation is authorized by this specification. Existing USD 0 and explicit approval gates always apply.

## Reusable workflow layer
The `prompts/workflows/` directory defines a provider-neutral sequence:
1. Master creative brief.
2. Approved story to storyboard.
3. Storyboard to one-shot packages.
4. Animation blocking and motion plan.
5. Production readiness checklist.

A workflow must declare required inputs, output structure, failure conditions and owner gates. If a required input is missing, mark it as an owner question instead of inventing it. Use stable IDs for stories, shots, characters, environments and assets so references can be traced across files.

## Placeholder and output contract
- Every bracketed placeholder must be defined in an Inputs section or inherited explicitly from a named approved document.
- Use `[OWNER INPUT REQUIRED: ...]` for decisions that cannot be inferred safely.
- Every production prompt must specify a testable output structure and review criteria.
- Separate creative direction from provider-specific model parameters.
- Keep image, video, audio and 3D operations distinct; do not assume one model or provider supports all modalities.
- Distinguish planning approval, generation-batch approval and publishing approval. They are separate gates.
- A zero-cost check must cover the entire batch and any retries, audio, upscaling, storage and export—not merely the first generation call.
