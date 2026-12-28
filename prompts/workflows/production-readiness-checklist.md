# Workflow Prompt — Production Readiness and Release Checklist

**ID:** FLOW-READINESS-01  
**Version:** 1.0  
**Medium:** Cloud-MCP production gate; applies to image, video, audio and 3D

## Inputs
- [APPROVED_CREATIVE_BRIEF]
- [SHOT_PACKAGES]
- [CONNECTED_PROVIDER_AND_TOOL]
- [LIVE_ACCOUNT_ENTITLEMENT_EVIDENCE]
- [LIVE_MODEL_SCHEMA]
- [CURRENT_COST_QUOTE]
- [MODEL_AND_PLATFORM_TERMS]
- [ASSET_RIGHTS_REGISTER]
- [OWNER_BATCH_APPROVAL]
- [DELIVERY_AND_PUBLISHING_APPROVALS]

## Prompt
Audit readiness without submitting any job. Mark every item PASS, FAIL or UNKNOWN and cite the evidence/date for every PASS.

### Creative readiness
- Script, audience, style, runtime and aspect ratio are approved.
- Storyboard and shot packages are internally consistent.
- Character/environment invariants and language versions are defined.
- Every source/reference asset has a recorded provenance and rights decision.
- Known safety, likeness, trademark and copyright risks are addressed.

### Provider and cost readiness
- The connected MCP tool and exact model are available to this account now.
- Current account plan and entitlement are verified, not inferred from catalogue presence.
- Exact requested operation, duration, resolution, aspect ratio, references and audio options are supported by the live schema.
- The current quote or entitlement evidence proves the full requested batch costs USD 0, including retries, upscaling, audio, storage and export where applicable.
- No paid credits, subscription, top-up, trial activation, local rendering or unapproved fallback is required.
- Watermark, export, retention, privacy and model-provider terms are acceptable.
- Commercial use and any attribution requirements are documented for both platform and model provider.

### Owner authorization
- The owner explicitly approves this exact batch, including shot IDs, quantity, settings and provider.
- Publishing is separately approved; generation approval is not publishing approval.

If any item is FAIL or UNKNOWN, production remains blocked. Never treat a free catalogue listing, public voice, free trial offer or a successful unrelated proof of concept as proof of zero-cost production access.

## Output
Return a blocker-first PASS / FAIL / UNKNOWN table, evidence references, exact missing decisions, and the next safe action. Do not submit a generation, activate a trial, spend credits, render, or publish.
