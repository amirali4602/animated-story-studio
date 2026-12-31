# Asset Provenance and Lineage Register

**Template version:** 1.0  
**Purpose:** Trace every source, generated, edited and exported asset without implying that the asset exists or has passed rights review.

## Episode header
- Episode ID: [EPISODE_ID]
- Register owner: [OWNER]
- Last updated: [DATE]
- Storage / access location: [APPROVED_LOCATION]
- Publication target: [PLATFORM / NOT APPROVED]

## Asset records

Duplicate for each asset. Never reuse an asset ID, even when an asset is superseded.

| Field | Value |
|---|---|
| Asset ID | [AST-0001] |
| Asset type | [SCRIPT / IMAGE / VIDEO / AUDIO / MODEL / FONT / SUBTITLE / PROJECT / EXPORT] |
| Human-readable name | [NAME] |
| Episode / shot / entity IDs | [EP / SHOT / CHAR / ENV / PROP IDS] |
| Role | [SOURCE / REFERENCE / GENERATED / EDITED / FINAL / TEST ONLY] |
| Parent asset IDs | [PARENT IDS OR NONE] |
| Version | [v1.0] |
| Provider / tool / model | [EXACT PROVIDER, TOOL AND MODEL OR N/A] |
| Creator / account context | [OWNER / PROVIDER / THIRD PARTY; NON-SENSITIVE IDENTIFIER ONLY] |
| Created / retrieved date | [UTC DATE] |
| Source URL / job ID / media ID | [REFERENCE] |
| File name / media type / dimensions / duration | [METADATA] |
| Content hash | [SHA-256 IF AVAILABLE; OTHERWISE UNKNOWN] |
| Prompt ID and version | [PROMPT REF OR N/A] |
| Generation parameters | [EXACT VERIFIED SETTINGS OR N/A] |
| Cost evidence | [USD 0 ENTITLEMENT / QUOTE / PAID / UNKNOWN] |
| Watermark / export restrictions | [DETAILS / UNKNOWN] |
| License / terms version and date | [REFERENCE] |
| Rights basis | [PUBLIC DOMAIN / CC LICENSE / ORIGINAL / PROVIDER TERMS / OTHER] |
| Required attribution / ShareAlike | [TEXT / NONE / UNKNOWN] |
| Consent / likeness / trademark review | [PASS / FAIL / N/A / UNKNOWN] |
| Commercial-use status | [PASS / FAIL / UNKNOWN] |
| Territory / platform limitations | [DETAILS / UNKNOWN] |
| Owner approval reference | [DECISION / PENDING] |
| Review status | [UNREVIEWED / REVIEW / ACCEPTED / REJECTED] |
| Supersedes / superseded by | [ASSET IDS / NONE] |
| Notes / evidence links | [DETAILS] |

## Lineage rules
1. A derivative asset lists every parent source/reference and the operation that transformed it.
2. A generated asset links to its exact prompt version, provider tool/model, job ID, settings, cost evidence and applicable terms.
3. A final export links to all included shot, audio, subtitle, font and graphic assets.
4. A public-domain label on one source does not clear other sources or derivative rights.
5. A provider's commercial-use permission does not clear third-party input rights, likeness rights, trademarks or platform obligations.
6. Unknown rights, costs, watermark/export limits or provenance block production/release.
7. Store only the minimum necessary evidence; do not store credentials, access tokens or private account data in this register or Git.
8. Keep large binary media outside Git unless there is a documented reason and owner approval.

## Change and review log

| Date | Asset ID | Change / decision | Evidence | Reviewer | Approval |
|---|---|---|---|---|---|
| [DATE] | [AST-ID] | [DETAIL] | [LINK / REF] | [REVIEWER] | [PENDING / APPROVED] |

## Export manifest
For each delivery candidate, list:
- Export ID and version.
- Included shot/video asset IDs and exact order.
- Narration/music/SFX IDs and mix version.
- Subtitle/caption IDs and language.
- Aspect ratio, resolution, frame rate, codec and duration.
- Cloud project/render job and output media ID.
- Provider entitlement, export/watermark and commercial-use evidence.
- QC result and owner publishing approval.

A complete register is traceability evidence only. It does not itself grant rights or authorize generation, rendering or publishing.
