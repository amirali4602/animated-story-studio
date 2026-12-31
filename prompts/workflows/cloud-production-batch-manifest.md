# Workflow Prompt — Cloud Production Batch Manifest

**ID:** FLOW-CLOUD-BATCH-MANIFEST-01  
**Version:** 1.0  
**Medium:** Provider-neutral planning and preflight; no provider jobs are submitted.

## Purpose

Convert an approved episode/shot package into a deterministic, reviewable cloud-production batch plan. The manifest is an interchange and approval artifact, not an executable job file. It must be reviewed against the exact connected provider tool contracts before any implementation or generation.

## Required inputs

- Approved episode brief, script version and runtime.
- Approved shot list and continuity ledger.
- One self-contained shot package per proposed shot.
- Character, environment, prop and style bible versions.
- Asset provenance register and source/rights evidence.
- Target aspect ratio, resolution, frame rate and delivery format (if known).
- Required language/audio/subtitle tracks and cue IDs.
- Exact provider account/plan evidence, model catalogue and tool schemas (only when a provider is connected).
- Owner-approved cost ceiling (default USD 0) and explicit approval reference (if any).

If an input is missing, record BLOCKED — OWNER INPUT REQUIRED; do not infer it.

## Prompt

Act as a production coordinator and technical preflight reviewer. Produce a provider-neutral batch manifest for the supplied episode. Do not call tools, submit jobs, reserve credits, activate trials, render, upload or publish.

### A. Episode-level manifest

Return:
- Episode ID and immutable script/brief/continuity versions.
- Output target and language tracks.
- Proposed batch ID and manifest version.
- Shot count, order and planned duration.
- Dependency graph: references → character/environment assets → shot clips → audio/subtitles → assembled export.
- Global style/character/environment invariants.
- Provider-independent acceptance criteria.
- Missing inputs, risks and owner decisions.

### B. Per-shot job specification

For each shot, include:
- Stable shot and asset IDs.
- Story beat and one primary visible action.
- Exact start/end state and continuity handoff.
- Character/prop/environment references and their versions.
- Prompt IDs/versions and approved negative constraints.
- Camera, composition, movement, lighting, palette and aspect ratio.
- Intended duration and acceptable duration tolerance.
- Required source/target media type and minimum metadata.
- Audio/narration/subtitle cue dependencies.
- Expected output and review criteria.
- Retry policy proposal and failure classification; do not invent provider retry support.

Do not copy an entire episode prompt into each shot if a reusable style/character reference can be linked. Never leave a shot dependent on unstated context.

### C. Provider adapter mapping (read-only planning)

Only when exact provider tool schemas are supplied, map each required field to:
- Exact tool/model field.
- Verified value or UNSUPPORTED / UNKNOWN.
- Required transformation, if any.
- Evidence source and date.

Do not assume that a model name implies a tool supports a field. Distinguish catalogue availability, account entitlement, free allowance, quoted cost and successful export as separate evidence.

### D. Cost, rights and policy gate

For every proposed job, record:
- Account plan and verified remaining allowance.
- Exact per-job price/credit quote and currency.
- Total worst-case batch cost, including retries, upscales, extensions, failed jobs and export/assembly steps.
- Watermark, resolution, duration, download and retention restrictions.
- Provider terms version/date and commercial-use status.
- Input/reference rights, attribution, consent, likeness and trademark status.
- Territory/platform limitations.
- Explicit owner batch approval reference.

The default cost ceiling is USD 0. If any cost, entitlement, retry charge, rights, watermark or export restriction is unknown, set the gate to BLOCKED. Never treat a free trial, free catalogue listing or zero-credit historical job as proof of a reusable free route.

### E. Execution ordering and recovery plan

Return a dependency-aware sequence, for example:
1. Validate source references and character/environment consistency.
2. Produce and review approved still/reference assets (only after separate approval).
3. Produce shot clips in small batches (only after separate approval).
4. Review outputs and record lineage before dependent jobs.
5. Produce narration/music/SFX as separately gated tracks.
6. Assemble shots and audio in the cloud.
7. Create localized subtitle tracks and export variants.
8. Perform technical and editorial QC.
9. Prepare publication package; publishing remains a separate approval.

For every stage, specify prerequisites, expected artifacts, failure handling, safe retry conditions, and whether a failure invalidates downstream work. Do not assume provider-side project persistence or multi-shot assembly unless evidenced.

### F. Output format

Return:
1. Human-readable readiness summary.
2. Machine-readable JSON manifest with stable IDs and explicit null/unknown values.
3. Provider capability mapping table.
4. Cost/rights gate table.
5. Dependency and recovery plan.
6. Open questions and exact owner approvals required.

The JSON is a planning record only. Do not present it as directly executable against any provider.

## Fail-closed acceptance gates

A batch is READY FOR OWNER REVIEW only when:
- Every shot has a complete self-contained package and continuity mapping.
- Every referenced asset exists and resolves to a provenance record.
- All provider fields are mapped to verified tool schemas or clearly marked unsupported.
- The exact account entitlement and all costs, including retries, are verified.
- Commercial rights, input rights, attribution and export restrictions pass.
- Output format and cloud assembly path are evidenced end-to-end.
- The manifest includes no credentials, tokens or private account identifiers.
- A human reviewer has checked the manifest for consistency.

A batch is APPROVED FOR EXECUTION only after the owner separately approves the exact manifest version and exact proposed jobs. Approval does not authorize spending beyond the documented ceiling or changes to model, settings, shot count, retry count or terms.

Any material change invalidates the approval and requires a new manifest version and owner decision.

## Status vocabulary

- DRAFT: incomplete planning.
- BLOCKED: one or more required inputs/evidence/rights/costs missing.
- READY FOR OWNER REVIEW: all preflight evidence present; not authorized to execute.
- APPROVED FOR EXECUTION: exact manifest version explicitly approved by owner.
- EXECUTED: jobs actually submitted; must link to job IDs and evidence.
- REJECTED: owner or reviewer declined the manifest.

**Safety rule:** this workflow never submits generation, audio, rendering, upload or publishing jobs. A planning manifest is not authorization.
