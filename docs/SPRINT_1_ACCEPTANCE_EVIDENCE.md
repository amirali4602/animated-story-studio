# Sprint 1 Acceptance Evidence — Zero-Budget MCP Gate

**Checked:** 2026-12-28  
**Repository baseline:** `555dbb24c43f7cce05e25fbd30eacb1d66ff85e1`  
**Scope:** Read-only provider/account checks and official platform policy research. No media generation, trial activation, paid action, publishing, or local rendering was performed.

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

Do not spend the remaining Higgsfield credits, use feature-specific free attempts, or start the eligible limited trial without explicit owner approval. Do not generate any media until the owner has approved the story/style and the commercial-use route is viable.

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

## Owner decisions still required

1. Confirm the country configured for the YouTube channel and the country of residence / account country relevant to the Instagram professional account. Do not infer either from the current device/IP estimate.
2. Choose the intended audience classification: **general audience** or **child-directed**.
3. Approve or decline the proposed pilot: **Zal and the Simurgh**, 60–90 seconds, vertical 9:16, original prose, proposed 2.5D storybook/cut-out direction.
4. Decide whether to authorize any future use of the already-included Higgsfield feature-specific free attempts or limited trial after reviewing exact use, output rights, watermark and limitations. No such use is authorized by this document.

## Recommended next step

Keep Sprint 1 open. Ask the owner for the three editorial/account decisions above. In parallel, research other genuinely zero-cost, commercially usable cloud MCP generation options and verify whether any can be used without trial activation or payment. Do not move to Sprint 2 or production until the acceptance gates pass.
