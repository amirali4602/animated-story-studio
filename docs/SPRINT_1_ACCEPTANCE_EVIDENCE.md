# Sprint 1 Acceptance Evidence — Zero-Budget MCP Gate

**Checked:** 2026-12-28  
**Repository baseline:** `555dbb24c43f7cce05e25fbd30eacb1d66ff85e1`  
**Scope:** Live provider/account checks, official platform policy research, owner decisions, and one explicitly authorized free Genjutsu motion-transfer experiment. No paid generation, trial activation, publishing, or local rendering was performed.

## Executive decision

**No complete, commercially usable, zero-budget MCP production route is verified yet.** The current account can legally use Higgsfield outputs commercially according to its published terms/help guidance, but its default text-to-video model is not affordable with the current 10-credit balance: a price-only quote for one 4-second, 720p, 9:16 Seedance 2.6 clip returned 28 credits. Runway's connected Free workspace has 0 credits and no available video-generation models. HeyGen has a remaining Free video allowance, but its current terms restrict Free-plan outputs to personal, non-commercial and internal evaluation use.

A cloud assembly capability exists in Higgsfield Editing Room: its MCP tool description says it can render a timeline of clips into one MP4 at no cost, with up to 200 clips and an optional audio clip. This is a promising assembly component, but it does not solve the missing commercially usable free source-footage generation route. It has not been exercised on project media.

## Live MCP account snapshot

### Higgsfield — connected, Free

Read-only account checks on 2026-12-28:
- Plan: `free`; current balance: **10 credits**.
- Free trial: eligible for an `mcp_limited` trial, but no trial is active. The trial was not started.
- Two feature-specific free counters:
  - One remaining motion-control group attempt covering `hf_mult_motion_control` / related motion-control and object-replacement job types, limited to 480p or 720p and up to 30 seconds.
  - One remaining Cameo attempt, up to 30 seconds.
- These counters are not a general text-to-video allowance.
- Default video model: Seedance 2.6. A price-only quote for a 4-second, 720p, 9:16 text-to-video request returned **28 credits**. The account has 10 credits, so the quote cannot be executed within the existing balance.
- The free motion-control counter requires reference image(s) and a driving/reference video; it is not a substitute for prompt-only story-shot generation.
- The Editing Room timeline renderer is documented by the connected MCP tool as a no-cost MP4 assembly operation for clips from the user's takes/results, with optional audio and up to 200 clips. This confirms a potential cloud assembly route, not a fully validated episode pipeline.
- Higgsfield's current Terms of Use §4.4 and its help-center explanation state that users retain rights in inputs/outputs and commercial use of outputs is not restricted by plan. Higgsfield may use content to improve its models; the owner should account for this data-use trade-off before uploading sensitive or unpublished material. Watermarks may be present on Free outputs.

Official references:
- https://higgsfield.ai/terms-of-use-agreement
- https://higgsfield.ai/creator-hub/help-center/account/who-owns-my-generations-and-can-i-use-them-commercially
- https://higgsfield.ai/blog/terms-of-use-privacy-policy-update

### Runway — connected, Free

Read-only workspace checks on 2026-12-28:
- Connected workspace: Free.
- Credits: 0 plan credits, 0 purchased credits, 0 total.
- `availableVideoModels` and `availableVideoGenerationModels` are empty.
- Current model catalogue marks video generation and editing operations as `plan_required` for the connected workspace.
- No zero-budget Runway video route is available in this workspace snapshot.

### HeyGen — connected, Free

Read-only account checks on 2026-12-28:
- Plan: Free.
- Account allowance snapshot: 1 of 1 regular video, 1 of 1 Video Agent video and 1 of 1 digital-twin allowance remaining; reset timestamp reported as 2026-12-31T23:59:59Z.
- The account's credit endpoint reports no credit wallet/paid credits.
- Video model catalogue includes HeyGen Video 1, but the Free-plan output rights are decisive: HeyGen's current Terms §3(c) license Free Plan output solely for personal, non-commercial and internal evaluation purposes. It expressly prohibits monetizing or using Free Plan output in revenue-generating products/services.
- HeyGen MCP also exposes a cloud studio tool that assembles scenes into one MP4 and generates an SRT subtitle file, and a cloud sandbox with FFmpeg for media editing. Those capabilities do not make Free-plan output commercially usable; do not use Free-plan HeyGen output in the monetized pilot.

Official references:
- https://www.heygen.com/terms
- https://help.heygen.com/en/articles/15125761-heygen-credit-based-pricing-plans-subscriptions-explained
- https://www.heygen.com/pricing

## Production gate result

| Requirement | Finding | Gate |
|---|---|---|
| Cloud generation via ChatGPT MCP | All three providers connected | Pass |
| Commercial-use output at USD 0 | Higgsfield terms permit commercial use, but current general video quote exceeds 10-credit balance; free counters are feature-specific | **Blocked** |
| Runway Free video | No available models and 0 credits | Blocked |
| HeyGen Free video for monetized content | Free output license is non-commercial | Blocked |
| Cloud assembly to one MP4 | Higgsfield Editing Room documents a no-cost timeline render; not yet tested on episode media | Partial |
| Complete zero-budget commercial episode path | No source-generation route verified | **Not passed** |

Owner approval was received on 2026-12-28 for the Zal/Simurgh pilot and use of suitable included feature-specific free attempts. One Genjutsu attempt was consumed for the motion-transfer test below. No paid credits were spent and no trial was started. Do not spend the remaining 10 paid credits or start the eligible limited trial without further explicit approval.

## YouTube and Instagram monetization research

- Germany appears in YouTube's current expanded YPP country list. Country-list presence does not establish this owner's channel country, AdSense eligibility, or in-account status.
- The expanded YPP entry thresholds are generally 500 subscribers, 3 public uploads in 90 days, and either 3,000 valid public watch hours in 12 months or 3 million valid Shorts views in 90 days. Full ad-revenue sharing generally requires 1,000 subscribers plus either 4,000 valid public watch hours in 12 months or 10 million valid Shorts views in 90 days. Actual channel eligibility is shown in YouTube Studio's Earn area.
- Instagram monetization requires the creator to reside in an eligible country where the specific monetization product is available, meet account/content policy requirements and maintain an established authentic presence. Eligibility must be checked in the account's Professional Dashboard / Meta Business Suite; it cannot be inferred from device location.
- Instagram policy excludes repetitive, high-volume mass-produced content where each piece does not meaningfully require the creator's individual creative/editorial contribution. AI tools are not automatically disqualifying; the finished work must still express original creative contribution.
- Meta's 2026-12-02 update says unlabeled realistic AI-generated content requiring disclosure may be made ineligible for recommendations. Assess realistic elements and self-disclose when required; stylized fantasy animation is not automatically equivalent to photorealistic synthetic media.

Official references:
- https://support.google.com/youtube/answer/13429240
- https://support.google.com/youtube/answer/94522
- https://support.google.com/youtube/answer/72851
- https://www.facebook.com/help/instagram/512371932629820
- https://business.facebook.com/business/learn/lessons/understand-monetization-eligibility-status
- https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/

## Owner decisions — confirmed 2026-12-28

- **YouTube country:** No channel has been created yet. This does not block creative development. Choose the channel country truthfully when creating the channel; verify current YouTube Studio settings and monetization eligibility then.
- **Instagram country/residence:** Still unconfirmed. Verify actual residence and in-account eligibility in Professional Dashboard / Meta Business Suite before monetization planning.
- **Audience:** Owner chose “every age.” Operational classification for this project is **general audience / family-friendly**, not specifically child-directed. Reassess the actual finished content against YouTube's Made for Kids factors before upload; an all-ages tone alone does not settle the legal/platform classification.
- **Pilot:** Owner explicitly approved *Zal and the Simurgh*, 60–90 seconds, vertical 9:16, original prose, proposed original 2.5D storybook/cut-out visual direction.
- **Free experiment:** Owner explicitly authorized use of suitable existing Higgsfield feature-specific free attempts. One Genjutsu motion-control attempt was submitted. Do not use paid credits or start a trial.

## Free Genjutsu motion-transfer experiment

- Provider/account: Higgsfield Free; balance before and after submission remained **10 paid credits**.
- Free counter: Genjutsu / motion-control group changed from 1 remaining to **0 remaining**. Cameo remains **1**.
- Model: hf_mult_motion_control (Genjutsu), 480p.
- Job ID: 22493e61-f7a7-4d15-81d3-299b02317c8f.
- Last observed status: **in_progress** after multiple 15-second waits; no completed output has been verified yet.
- Subject reference: public-domain-mark reproduction of a Shah Tahmasp Shahnameh Simurgh miniature, circa 1525–1530: https://commons.wikimedia.org/wiki/File:S%C3%AEmurgh.jpg. It is a temporary experiment reference only, not the original final pilot design.
- Driving video: John Samuel, “Flying Birds.webm”, 6.7 seconds, own work, CC BY-SA 4.0: https://commons.wikimedia.org/wiki/File:Flying_Birds.webm. If the result is distributed, comply with attribution and applicable ShareAlike obligations.
- The direct Wikimedia image URL initially returned HTTP 429 before a job was submitted. The source image and a trimmed 6.5-second, 720p MP4 driving clip were then uploaded through Higgsfield's confirmed media-upload flow.
- Uploaded media IDs: image 1dab56e5-01cb-436b-a8e5-417fd82c868c; video b9aa5716-d06e-460f-983d-e346c1dbcf49.
- Prompt and source credits are stored in prompts/pilots/zal-simurgh/11-genjutsu-flight-test.md.
- **Cameo was not used:** its live model description says it replaces people in a source video with photos of consenting people. That does not fit a mythical bird shot; preserve the remaining attempt unless the owner approves a separate use case with appropriate photo ownership/consent.
- No paid credits were spent, no trial was activated, and no content was published.

## Recommended next step

Keep Sprint 1 open. Wait for the Genjutsu job to reach a terminal state, review the result for motion fidelity and artifact quality, and decide whether the motion-control route is useful for the pilot. Continue searching for a commercially usable zero-budget route for the remaining shots and test the no-cost cloud assembly stage only when there are authorized episode clips.

## Recommended next step

Keep Sprint 1 open. Ask the owner for the three editorial/account decisions above. In parallel, research other genuinely zero-cost, commercially usable cloud MCP generation options and verify whether any can be used without trial activation or payment. Do not move to Sprint 2 or production until the acceptance gates pass.


## Live completion update — 2026-12-28
- Genjutsu job `22493e61-f7a7-4d15-81d3-299b02317c8f` completed successfully. Output: 7-second, 1280×720 MP4, motion-control proof of concept. Payment source was the included free generation; credits charged: 0. The output was displayed to the owner (result media ID `f8663287-acd4-43cd-b99e-3cdcf838630f`). Owner review of motion quality/artifacts and suitability remains outstanding. This experiment's historical miniature and CC BY-SA driving footage are not the final pilot asset set.
- Cloud Editing Room timeline render test succeeded with that 7-second experiment clip. Render job `2b5bf8c6-2d02-413b-a3e5-c10770eb0a66` reached `completed`; its MP4 was displayed. This proves single-clip cloud MP4 assembly works at no credit cost; it does not prove complete episode assembly with multiple shots, narration, captions or translations.
- Higgsfield account remains Free with 10 paid credits, Genjutsu counter 0, Cameo counter 1 and limited trial eligible but inactive. The current model catalogue includes text-to-video models, but the live balance has no general free text-to-video counter and `unlim_available=false`. A previously checked 4-second Seedance 2.6 720p generation cost 28 credits, exceeding the current 10-credit balance. Do not activate trial or spend credits.
- Conclusion: the cloud assembly component is now technically validated for a simple clip; the zero-budget commercially usable generation gate remains blocked/unverified. Continue Sprint 1 only.


## Provider recheck and status correction — 2026-12-28
- The completed Genjutsu result and single-clip cloud MP4 render are recorded above. The job is no longer in progress. Owner visual assessment remains outstanding.
- Fresh Higgsfield balance: Free plan, 10 paid credits; Genjutsu/motion-control free counter 0; Cameo free counter 1; limited trial eligible but inactive; no general video free-generation counter. Do not spend paid credits or activate trial.
- Fresh Runway workspace check: authenticated, model availability known and fresh, but available video-generation, video-reference, video-edit and motion model lists are all empty. The returned model catalogue lists available options as plan_required (Standard minimum). This workspace does not currently provide a zero-budget video generation path.
- Fresh HeyGen account check: Free plan; remaining allowances are 1 regular video, 1 Video Agent video and 1 digital twin, with reset at 2026-12-31T23:59:59Z. Existing rights research in this project records HeyGen Free output as non-commercial; therefore it does not qualify for the monetized pilot unless current terms are independently verified to permit commercial use. No HeyGen generation was started.
- No complete commercially usable USD 0 MCP video-generation route is currently verified. Cloud assembly is validated only for one short clip, not for the full episode workflow.
- Latest PR head at this check: cb8d2ec0fc72aa7e5a8dfb9a58b55f4ccce7d047. GitHub returned no push or pull_request Actions runs for that exact SHA. Earlier run #83 passed only on d00ed947daa1d8f9c6c154b1632121b1cff8bde3.


## Owner review and new cloud-generation candidate — 2026-12-28
- Owner reviewed the displayed Genjutsu motion-transfer result and confirmed that the video looks fine. This is the first recorded visual acceptance of the motion test; it is accepted as a limited motion-technique proof of concept, not as final pilot artwork.
- Owner noted the clip has no audio. The test was a motion-transfer visual experiment; it was not specified as a sound-generation test. Record it as silent and keep narration, music and sound effects as separate cloud-audio/post-production requirements. Do not regenerate the clip or spend credits to add audio.
- The result remains 7 seconds, 1280×720, media ID `f8663287-acd4-43cd-b99e-3cdcf838630f`; no paid credits were charged. Its historical miniature and CC BY-SA 4.0 driving-video provenance still applies; do not treat it as final original pilot artwork.
- New candidate discovered from Coverr's official MCP and license pages (checked 2026-12-28): remote MCP endpoint `https://mcp.coverr.co/mcp`; its official FAQ states the Free account has 1,000 AI-generation credits per month and 50 API calls/hour. Its official license says user-created AI generations are owned by the user as between user and Coverr and may be used/sold commercially; model-provider rules also apply. Free API posts using API content must include one "Videos by Coverr (coverr.co)" credit in each post description/caption. Source: https://coverr.co/mcp and https://coverr.co/license.
- Coverr is a promising candidate, not yet accepted as a production route: the user's account is not connected/verified in this ChatGPT workspace; actual available credits, model catalog, per-generation credit prices, watermark/export limits and provider/model terms remain unverified. Do not create an account, connect credentials, or generate on the user's behalf. Ask the owner to connect Coverr through a supported custom MCP connector and then inspect read-only account/model/price tools before any generation.
- Coverr's own license warns that model-provider terms also apply and that users bear responsibility for generated IP/likeness issues. Review exact model terms and inspect outputs before publishing.
- Hugging Face Inference Providers Free accounts currently receive no included inference credits, so they are not a free video-generation fallback. Official pricing: https://huggingface.co/docs/inference-providers/pricing.
- CI refresh for prior PR #3 head `e90c64de518eae0e2c5560dec24009dcd4ba50c6`: pull_request run #105 and push run #104 both failed. The validator failure is specific and reproducible: `prompts/NEXT_STEP.md` is missing the exact required heading marker `MANDATORY END-OF-SESSION DELIVERABLE`; the file used a different heading. Fix the heading and rerun CI on the new exact head. Do not report CI as passing until the new exact-head run succeeds.
- PR #3 remains open, draft, mergeable and unmerged; no review submissions or inline review threads. Do not merge without explicit owner approval.
- Sprint 1 remains IN PROGRESS. Coverr connection and read-only account/model/cost verification are the next gate. Do not use paid credits, start trials, publish, or move to Sprint 2 until the complete commercial zero-budget route and cloud audio/assembly path are validated.


## Documentation CI repair — 2026-12-28
- The previous exact PR head `e90c64de518eae0e2c5560dec24009dcd4ba50c6` failed push run #104 and PR run #105 because `prompts/NEXT_STEP.md` did not contain the validator's exact required marker `MANDATORY END-OF-SESSION DELIVERABLE`.
- The marker was restored. Push run #111 passed on exact commit `7e1ddbb22739c61276ef0aced965c190b3d8e669`. PR run #112's validation step also passed; cleanup was still running at the last observation.


## Coverr connection and pricing qualification — 2026-12-28
- No Coverr-specific MCP tools are exposed in this ChatGPT workspace, and plugin-directory discovery returned no Coverr connector. No Coverr account information has been queried.
- OpenAI's current custom-MCP documentation lists Business and Enterprise/Edu workspaces for custom MCP server connections on web. The current account is Free, so the owner cannot be instructed to add a custom remote MCP connector here as though the feature were available. Do not recommend a paid plan; USD 0 remains the project constraint. Source: https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- Coverr's official marketing FAQ says Free includes 1,000 monthly AI credits; its technical MCP docs say AI generation requires an active Coverr subscription with available credits and is not part of the free API tier. This is a material documentation conflict. No free-generation claim is accepted until `get_account_status` confirms the actual account entitlements through a connected read-only MCP tool.
- The technical docs identify read-only account/model discovery tools and reportable model prices, durations, resolutions, aspect ratios and parallel limits. Video is charged per second; generation endpoints spend credits. No generation was attempted.
- Coverr's AI-generation license allows the user's own generated outputs to be used/sold commercially as between the user and Coverr, subject to model-provider terms and the user's responsibility for IP/likeness risks. Free API stock-content posts have a one-per-post Coverr attribution requirement. Sources: https://api.coverr.co/docs/mcp ; https://coverr.co/license
- A provider API key was disclosed in chat. Treat it as compromised: owner should revoke it and create a replacement. Never place secrets in repository files, prompts, issues, or chat; enter replacements only in secure connector authentication UI.
- Acceptance status remains BLOCKED: no account balance, exact model price, generation limits, watermark/export restrictions, or model-specific commercial terms were verified. No paid plan, paid generation, top-up, trial, media generation, publishing or PR merge occurred.
