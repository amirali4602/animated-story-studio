# Project State

**Updated:** 2027-01-01  
**Repository:** https://github.com/amirali4602/animated-story-studio  
**Default branch:** `main`  
**Latest verified main SHA:** `913d81d0e4af786f96d032d5f90a72715a1b7e67`  
**Current work:** Sprint 3 continuity/localization pipeline and provider-neutral cloud batch preflight  
**Work branch:** `feat/sprint-03-continuity-and-localization-pipeline`  
**Open PR:** [#5 — Continuity and multilingual production pipeline](https://github.com/amirali4602/animated-story-studio/pull/5)  
**Latest verified branch head before current session's additions:** `15cf678543c8d342d0ec6b0dbff3f0796ffab183` (push #53038383255 and pull_request #53038388801 passed on this exact SHA; current additions require fresh exact-head verification).  
**Status:** PR #5 remains draft, clean and unmerged. Sprint 1 media-production gate remains blocked.

## Current live repository state
- PRs #1–#4 are merged. PR #5 is open, draft and unmerged; no owner merge approval has been given.
- Main is `913d81d0e4af786f96d032d5f90a72715a1b7e67`; current PR #5 head before this session's changes was `15cf678543c8d342d0ec6b0dbff3f0796ffab183`; both exact-head Actions passed.
- Exact-head GitHub Actions passed on `15cf678543c8d342d0ec6b0dbff3f0796ffab183`: push #53038383255 and pull_request #53038388801.
- PR #5 currently has 23 changed paths, 1,574 additions and 564 deletions. No submitted reviews or inline review threads were present. Recheck mergeability after the latest successful Actions and after any new commit.
- No standalone open issues were returned; issue #5 is the pull-request-linked issue for PR #5.
- Sprint 3 includes continuity and provenance templates, the eight-shot pilot seed, multilingual narration/subtitle drafts, a planning-only audio cue sheet and seeded asset register. Text-only editorial review corrected narration cue-to-shot alignment across EN/FA/DE cue matrices and SRT drafts; NAR-008 remains dense, native review and actual player QA remain outstanding.
- Added `prompts/workflows/cloud-production-batch-manifest.md` and applied it to the eight-shot pilot in `stories/pilots/zal-simurgh/EPISODE_001_BATCH_MANIFEST.md`. The manifest is explicitly BLOCKED: provider/tool mapping, complete USD 0 entitlement, retry-inclusive costs, rights/export evidence and multi-shot assembly remain unverified; it never submits jobs.
- No new media generation, audio synthesis, rendering, credit spend, trial activation or publishing occurred.
- Provider/account details in historical sections are snapshots, not current entitlement evidence. Refresh read-only before any production gate review.

## Current work and next actions
1. Continue provider-independent preflight by validating character/environment bibles and self-contained shot packages; 14 text-only validation cases have now been reviewed and recorded.
2. Correct stale project-status and handoff references when encountered; historical log entries remain for traceability.
3. Keep PR #5 draft/unmerged until the owner explicitly approves merge.
4. Keep Sprint 1 production blocked until a complete commercially usable USD 0 MCP generation route and multi-shot cloud assembly are evidenced.
5. No generation, synthesis, rendering, paid-credit spend, trial activation or publishing without separate explicit owner approval.

## Historical project record
The sections below retain earlier research and decisions for traceability. Where an older status line conflicts with the current live state above, the current live state above takes precedence.

## Project decisions and permanent constraints
- Support 2D and 3D.
- Style directions: anime-inspired, Roblox, stickman, cartoon, cinematic, clay/stop-motion.
- Platforms: YouTube and Instagram.
- Languages: English, Persian and German.
- Budget: USD 0 unless explicitly changed by the owner.
- No paid subscriptions, purchases, paid generation or trial starts without explicit approval.
- Keep every reusable prompt in a separate file.
- Preserve research and evidence in GitHub; never invent capabilities, credits, pricing, availability or copyright permissions.
- Never merge a PR without explicit owner approval.
- Every work session must finish with a complete, ready-to-copy next-session prompt in `prompts/NEXT_STEP.md` and the final response.

## Sprint 1 research status
- Connected account snapshot from 2026-12-27 is documented in `docs/SPRINT_1_RESEARCH.md`; recheck balances before production.
- Cloud-first AI generation architecture is documented in `docs/AI_GENERATION_ARCHITECTURE.md`; Higgsfield, Runway and HeyGen MCP integrations are connected.
- Live 2026-12-28 check: Higgsfield exposes video/image/audio/3D generation tools and video models, but the currently visible free counters are feature-specific; Runway is Free with 0 credits and no video models available; HeyGen is Free and its free outputs are non-commercial under the previously checked terms.
- Local animation/rendering tools are no longer the default or a required production dependency. Cloud assembly/editing through MCP is preferred; any local fallback requires owner approval.
- The directly checked Atkinson scan is catalogued as a 1892 Routledge copy, not a 1900 edition. It was cross-checked against the Persian Shahnameh text on Ganjoor and scholarly reference material. Rights record: `stories/sources/zal-simurgh-rights.md`.
- Owner approved the Zal and the Simurgh pilot on 2026-12-28: 60–90 seconds, vertical 9:16, original-prose 2.5D storybook/cut-out animation. An English script draft and eight-shot storyboard are in stories/pilots/zal-simurgh/EPISODE_001.md; reusable prompts are separate files under prompts/pilots/zal-simurgh/.
- YouTube's expanded YPP includes Germany at country-list level; the owner's actual channel country/account eligibility is unknown. Instagram eligibility depends on residence, product availability and account standing; verify in Professional Dashboard.
- Owner chose content suitable for every age. Project default is general audience / family-friendly, not specifically child-directed; reassess YouTube Made for Kids classification against the actual finished upload.

## Sprint 1 acceptance gates
- [x] Cross-check the Persian Zal source against the historical Atkinson scan and scholarly references; document corrected edition metadata and conditional rights assessment.
- [x] Record the owner's cloud AI/MCP-only animation-generation requirement and document connected provider capabilities and limitations.
- [ ] Verify actual YouTube channel country and Instagram professional-account country/residence and in-account monetization eligibility.
- [x] Confirm intended audience and owner approval of pilot story/style (general audience / family-friendly; Zal and the Simurgh approved).
- [ ] Verify the documentation-integrity GitHub Actions run against the exact final PR head.
- [ ] Verify a complete commercially usable zero-budget MCP generation path and cloud assembly feasibility before full pilot production.
- [ ] Complete Sprint 1 acceptance review before beginning the prompt-library sprint.

## End-of-session handoff
Update `PROJECT_STATE.md`, `TODO.md` and `prompts/NEXT_STEP.md` every session; update `docs/CHATGPT_HANDOFF.md` whenever rules change. Verify exact final commit and changed paths. Include the complete ready-to-copy next-session prompt in the final response. A summary or offer to continue is not sufficient.


## Live state refresh — 2026-12-28 after PR #2 merge
- PR #2 was merged by the owner at 2026-12-28 07:06:57Z. Current main baseline: `555dbb24c43f7cce05e25fbd30eacb1d66ff85e1`.
- GitHub Actions documentation validation run #38 passed on that exact main SHA. PRs #1 and #2 are merged; no open issues were returned. Branches: `main`, `research/sprint-01-acceptance-evidence`, `research/sprint-01-creative-system`.
- New live MCP gate evidence: Higgsfield Free balance 10 credits; 4-second Seedance 2.6 720p vertical price quote = 28 credits. Feature-specific motion-control/Cameo counters do not provide general prompt-only video generation. Higgsfield Editing Room offers a documented no-cost cloud MP4 timeline renderer, not yet tested on episode media.
- Runway Free: 0 credits, no available video models. HeyGen Free: 1 regular video and 1 Video Agent video allowance remaining in account snapshot, but Free Plan output is non-commercial under current terms.
- Result: no complete commercially usable USD 0 MCP generation + assembly route verified. See `docs/SPRINT_1_ACCEPTANCE_EVIDENCE.md`.
- YouTube expanded YPP country list includes Germany, but actual channel country and account eligibility remain unknown. Instagram eligibility depends on residence, product availability and account standing; check the in-account dashboard.
- Sprint 1 remains IN PROGRESS. Owner decisions pending: actual account countries, audience classification, and pilot/story/style approval. No media generated, no trial started, no credits spent.

## Updated Sprint 1 acceptance gates
- [x] Recheck connected MCP account balances, model access, feature-specific free counters and current provider terms.
- [x] Verify the Higgsfield Editing Room cloud MP4 timeline-render capability from its MCP tool contract.
- [x] Research official YouTube expanded YPP country/threshold and Instagram monetization eligibility/policy pages.
- [ ] Find a complete commercially usable zero-budget MCP generation route; current provider accounts do not pass this gate.
- [ ] Confirm YouTube channel country and Instagram professional-account country/residence and in-account eligibility.
- [ ] Confirm intended audience classification and owner approval of pilot story/style.
- [ ] Complete Sprint 1 acceptance review before beginning Sprint 2.


## Owner decisions and pilot pre-production — 2026-12-28
- YouTube channel has not yet been created. Channel country is not a blocker for creative development; choose it truthfully during setup and verify YouTube Studio eligibility later.
- Instagram country/residence and in-account monetization eligibility remain unverified.
- Audience: owner chose “every age”; project default is general audience / family-friendly, not specifically child-directed. Assess the actual finished content against platform Made for Kids factors before upload.
- Pilot approved: Zal and the Simurgh, 60–90 seconds, vertical 9:16, original prose, original 2.5D storybook/cut-out visual direction.
- Episode script and eight-shot storyboard: stories/pilots/zal-simurgh/EPISODE_001.md.
- Reusable visual style, character and per-shot prompts: prompts/pilots/zal-simurgh/.
- Owner authorized suitable included Higgsfield free attempts. One Genjutsu motion-control attempt was submitted using a public-domain historical Simurgh reference and a CC BY-SA 4.0 bird-flight driving clip.
- Genjutsu job 22493e61-f7a7-4d15-81d3-299b02317c8f was last observed in_progress. Free motion-control counter is now 0; Cameo counter remains 1; paid credit balance remains 10; limited trial remains inactive.
- Cameo is not suitable for this bird shot because its current model description requires a video with people to replace and photos of consenting people. Do not spend that attempt without a separate approved use case.
- No paid generation, trial activation, or publishing occurred. Keep Sprint 1 open until the test is reviewed and a commercially usable zero-budget route for remaining shots and cloud assembly is verified.


## Latest session update — owner decisions and pilot experiment
- Current PR #3 head before the final handoff prompt commit: 0b2e1060e3a43c59fe72e5c0dbbbf0f5c75ac666. PR #3 remains open, draft and unmerged.
- Owner confirmed family-friendly general audience / every age, approved the Zal and the Simurgh 60–90 second vertical 9:16 original-prose 2.5D storybook pilot, and authorized suitable existing feature-specific free attempts.
- No YouTube channel exists yet; channel country selection can wait until setup. Instagram residence/account country remains unconfirmed.
- Added original narration and eight-shot storyboard in stories/pilots/zal-simurgh/EPISODE_001.md, plus separate style, character, eight shot and experiment prompt files under prompts/pilots/zal-simurgh/.
- One Higgsfield Genjutsu motion-control free attempt was submitted: job 22493e61-f7a7-4d15-81d3-299b02317c8f. Last observed in_progress. Do not resubmit.
- Higgsfield balance after submission: 10 paid credits; Genjutsu free counter 0; Cameo counter 1; limited trial inactive. No paid credits spent.
- Cameo was preserved because its current model description requires a people-containing video and consenting people's photos; it is not appropriate for the Simurgh bird shot.
- Test references: historical Shah Tahmasp Simurgh miniature (Public Domain Mark) as a temporary test reference only; John Samuel's Flying Birds clip (CC BY-SA 4.0) as driving motion. Preserve attribution/ShareAlike obligations if distributing a derivative. Final pilot assets must be original.
- Run #54 success is tied to older SHA 50ee3e7f65aadfc283e8d0b06bf1589b48d47827 only; verify Actions for the latest branch head before claiming CI success.
- Sprint 1 remains IN PROGRESS; review the test and verify a full zero-budget commercial generation plus cloud-assembly route before full production.


## Session continuation — 2026-12-28: Genjutsu completion and cloud-render proof
- Refreshed live repository: main remains `555dbb24c43f7cce05e25fbd30eacb1d66ff85e1`; PR #3 remains open/draft/unmerged on `research/sprint-01-zero-budget-mcp-gate`. PR #3 has no submitted reviews or inline review threads. Latest confirmed branch commit at session start: `d00ed947daa1d8f9c6c154b1632121b1cff8bde3`.
- GitHub Actions run #83 passed on the exact PR head `d00ed947daa1d8f9c6c154b1632121b1cff8bde3` (Project documentation validation). Do not merge without explicit owner approval.
- Genjutsu job `22493e61-f7a7-4d15-81d3-299b02317c8f` reached `completed`. It generated a 7-second 1280×720 MP4 using the single owner-authorized free motion-control attempt; payment source was `free_generation`, charged credits 0. Result media ID after opening the result: `f8663287-acd4-43cd-b99e-3cdcf838630f`. The output is a proof of concept only, using the historical Simurgh miniature and CC BY-SA 4.0 driving footage; it is not approved final pilot artwork. The result was displayed to the owner for review; visual quality/usefulness remains unassessed in this record.
- Successfully tested cloud-only Editing Room timeline rendering using that completed 7-second experiment clip: render job `2b5bf8c6-2d02-413b-a3e5-c10770eb0a66`, status `completed`, output MP4 opened in result UI, media ID `f8663287-acd4-43cd-b99e-3cdcf838630f`. This confirms the cloud MP4 renderer works for a single authorized clip; it does not yet validate a full multi-shot episode, narration, captions or localization.
- Current Higgsfield balance: Free plan, 10 paid credits, Genjutsu/motion-control free attempts 0, Cameo 1, limited trial eligible but inactive. No paid credits spent and no trial started.
- Current video model catalogue exposes text-to-video options (including Seedance 2.6, Kling 4.5 Preview, MAGI-2 and Muse Video 2.0), but account balance exposes no general text-to-video free generation counter and no unlimited trial allowance (`unlim_available=false`). The 10-credit balance is insufficient for the previously checked 4-second Seedance 2.6 720p quote of 28 credits. Thus a complete zero-budget commercially usable generation path remains unverified.
- Editing Room project listing was empty before the timeline test; the successful direct timeline render is the concrete cloud assembly evidence.
- Sprint 1 remains IN PROGRESS. Next: owner review of displayed Genjutsu result; continue checking for a commercially usable no-cost MCP video-generation route without using paid credits/trial; if none exists, report the blocker and ask the owner before any paid/local fallback. Keep Cameo unused for this bird shot. Do not publish or merge.


## Live continuation checkpoint — 2026-12-28
- Current main baseline remains 555dbb24c43f7cce05e25fbd30eacb1d66ff85e1. PR #3 remains open, draft, unmerged; branch research/sprint-01-zero-budget-mcp-gate; latest head at refresh cb8d2ec0fc72aa7e5a8dfb9a58b55f4ccce7d047; mergeable true. No open issues found.
- Provider refresh: Higgsfield Free 10 paid credits, Genjutsu free counter 0, Cameo 1, limited trial eligible/inactive; no general video free counter. Runway workspace has no available video models (fresh availability check). HeyGen Free has 1 regular video and 1 Video Agent video allowance remaining, plus 1 digital-twin allowance; existing project rights evidence says Free output is non-commercial.
- Cloud Editing Room single-clip MP4 render succeeded, but complete multi-shot episode assembly is not verified. No complete commercially usable zero-budget MCP generation path is verified.
- No push or pull_request Actions runs were returned for exact head cb8d2ec0fc72aa7e5a8dfb9a58b55f4ccce7d047; run #83 applies only to older head d00ed947daa1d8f9c6c154b1632121b1cff8bde3.
- Sprint 1 remains IN PROGRESS; no paid generation, trial activation, publishing or PR merge.


## Final provider refresh — 2026-12-28
- PR #3 remains open/draft/unmerged and mergeable. No review submissions or review threads; no open issues. Current head before this state sync: 71b80f3ebec76a4b7109777fc8f6a911a4a83dce.
- Genjutsu experiment completed and displayed; owner quality assessment remains outstanding. Cloud Editing Room single-clip render completed; full episode assembly is not validated.
- Fresh Runway workspace check found no available video models. Fresh HeyGen account check found Free plan with 1 regular video, 1 Video Agent video and 1 digital-twin allowance remaining; existing project evidence says Free output is non-commercial. Fresh Higgsfield balance: 10 paid credits, Genjutsu 0, Cameo 1, trial eligible but inactive, no general free video allowance.
- There is still no verified commercially usable USD 0 MCP video-generation route. No generation, paid credits or trial started during this session.
- GitHub Actions returned no push or pull_request run for the checked latest PR head; run #83 passed only on the older SHA d00ed947daa1d8f9c6c154b1632121b1cff8bde3. Exact-head CI is pending.


## Session update — 2026-12-28: owner visual review, Coverr candidate and CI failure
- Refreshed live PR #3: open, draft, mergeable, unmerged; branch `research/sprint-01-zero-budget-mcp-gate`; head at session start `e90c64de518eae0e2c5560dec24009dcd4ba50c6`; base main `555dbb24c43f7cce05e25fbd30eacb1d66ff85e1`. No submitted reviews or inline review threads. Current PR file list includes 19 files. Do not merge without explicit approval.
- Owner reviewed the 7-second Genjutsu clip and said it looks fine. Record visual quality as accepted for a motion-transfer proof of concept only. Owner observed no audio; classify this test as silent, and keep narration/music/SFX as separate cloud-audio work. Do not regenerate or spend credits.
- New Coverr remote MCP candidate: `https://mcp.coverr.co/mcp`. Official Coverr FAQ states 1,000 AI-generation credits/month on Free and 50 API calls/hour; official license allows commercial use/sale of the user's own AI generations and requires one attribution credit in each free-API post using API content. Exact account balance, model prices, model-specific terms, export limits and watermark status remain unverified because Coverr is not connected. Treat it as promising, not approved for generation. Ask owner to connect it; then inspect read-only account/model/cost/rights details.
- Hugging Face Inference Providers Free accounts currently have no included inference credits; not a zero-budget video alternative.
- Exact prior PR head CI: run #105 (pull_request) and #104 (push) failed on `e90c64de518eae0e2c5560dec24009dcd4ba50c6`. Validator requires exact marker `MANDATORY END-OF-SESSION DELIVERABLE` in `prompts/NEXT_STEP.md`; fix it before relying on CI.
- Sprint 1 remains IN PROGRESS. Next: repair the handoff heading, rerun exact-head CI, and wait for owner to connect Coverr before read-only entitlement/cost verification. No paid generation, trial activation, publishing, or PR merge.


## Verification after owner review — 2026-12-28
- Documentation updates are on PR #3 branch. Latest observed commit after marker repair: `7e1ddbb22739c61276ef0aced965c190b3d8e669`.
- GitHub Actions push run #111 passed on that exact SHA. PR run #112 validation step passed; final cleanup was still in progress at last observation. Do not claim both runs fully completed until refreshed.
- Changed documentation paths: `docs/SPRINT_1_ACCEPTANCE_EVIDENCE.md`, `docs/AI_GENERATION_ARCHITECTURE.md`, `PROJECT_STATE.md`, `TODO.md`, `prompts/NEXT_STEP.md`.
- Owner visually accepted the Genjutsu clip as a motion-transfer proof of concept and noted it is silent. Audio remains separate. Coverr MCP is a promising unverified candidate; owner connection and read-only account/model/price checks are required.


## Final handoff refresh — 2026-12-28
- `prompts/NEXT_STEP.md` was refreshed after the CI marker repair; TODO records the exact prior passing push run #111 on `7e1ddbb22739c61276ef0aced965c190b3d8e669` and pending validation for the newer handoff-only commit.
- Current branch has subsequent documentation commits; refresh the exact PR head and Actions before reporting. PR #3 remains draft/unmerged; no merge was performed.


## Final verification — 2026-12-28
- Last fully verified PR head before this state-only note: `8bf8498b20c4d4f84f81ac721b7971e9d4139f14`; GitHub Actions push run #122 and pull_request run #123 both passed on that exact SHA.
- The current branch includes this final state note and a TODO update after that check; refresh Actions for the newest branch head before reporting tests for it.
- PR #3 remains open, draft and unmerged. It is mergeable at last refresh. No reviews or inline review threads. No merge or publishing occurred.


## Live continuation refresh — 2026-12-28 (latest session)
- Refreshed GitHub: main baseline remains `555dbb24c43f7cce05e25fbd30eacb1d66ff85e1`; PR #3 is open, draft, mergeable and unmerged on `research/sprint-01-zero-budget-mcp-gate` at exact head `efdba524bfc90ba0e7da087cd86fb9a3233ce278`.
- Exact-head GitHub Actions are now verified: push run #126 (ID 52256330011) and pull_request run #127 (ID 52256340526) both completed successfully on `efdba524bfc90ba0e7da087cd86fb9a3233ce278`.
- PR #3 has no submitted reviews and no inline review threads. No merge was performed.
- Owner has visually accepted the Genjutsu Simurgh motion-transfer clip as a proof of concept. It is silent; narration/music/SFX remain separate. Do not regenerate or spend credits.
- Coverr is still not connected in this ChatGPT workspace: no Coverr MCP tools are exposed in the connected tool inventory. Therefore its live account, models, per-generation cost, exports and model-specific rights remain unverified. Next step requires owner to connect the remote MCP endpoint using their own credentials; never paste credentials into chat. No generation was started.
- Sprint 1 remains IN PROGRESS. The previously proven cloud renderer covers one short clip only; full episode assembly/audio/captions/localization remain unverified. No paid credits, trial, publication or merge.


## Live continuation update — 2026-12-28: Coverr access and security gate
- Refreshed main: `555dbb24c43f7cce05e25fbd30eacb1d66ff85e1`. PR #3 remains open, draft, unmerged and currently mergeable on `research/sprint-01-zero-budget-mcp-gate`; exact head at this refresh: `5645f732709332c86dddccf1a9d92734c1570617`.
- Exact-head GitHub Actions validation: run #133, event `pull_request`, conclusion `success`, head SHA exactly `5645f732709332c86dddccf1a9d92734c1570617`. This is the latest verified head before this documentation update; the new commit still requires its own Actions run.
- PR #3 has no submitted reviews or inline review threads. Its current changed-file list has 18 paths. Do not merge without explicit owner approval.
- Coverr is still not connected: no Coverr-specific tool is exposed in the current ChatGPT tool inventory, and plugin-directory discovery did not find a Coverr connector.
- Important platform blocker: current ChatGPT custom-MCP documentation says custom MCP server connections are available for Business and Enterprise/Edu workspaces on web. This user's current ChatGPT plan is Free, so do not assume they can add a custom Coverr MCP connector here. Do not suggest a paid plan because the project budget is USD 0. Official OpenAI documentation: https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- Coverr documentation is internally inconsistent about Free generation: the Coverr MCP marketing FAQ says Free has 1,000 monthly AI credits, while the technical MCP API docs state generation requires an active Coverr subscription with available credits and is not part of the free API tier. Treat this as UNRESOLVED until a read-only `get_account_status` call is possible; never attempt a generation to test it.
- Coverr technical MCP docs expose read-only `get_account_status`, `list_ai_models`, `get_ai_model`, and `list_generations`; model records include price-per-unit, accepted durations, aspect ratios, resolutions and exact input fields. Video cost is per second. Generation is asynchronous and spends credits. Sources: https://api.coverr.co/docs/mcp and https://coverr.co/mcp
- Coverr's license permits commercial use/sale of user-created AI generations as between user and Coverr, but model-provider terms apply and the owner carries IP/likeness risk. Free API stock-content posts require one Coverr attribution per post; this is distinct from original AI generations. Source: https://coverr.co/license
- Security incident: an API key was pasted into chat. Do not copy it into any file, commit, issue, prompt, or tool call. Owner should revoke it and create a replacement before any future connection. Never request or accept replacement secrets in chat; use only the connector's secure authentication UI.
- No Coverr account, model, cost, duration, resolution, watermark/export or model-provider terms were verified live. No generation was started. No paid credits, subscription, top-up or trial was used. No publishing or merge occurred.
- Next: owner must first rotate the exposed key. Then determine whether an eligible ChatGPT workspace/custom-MCP connection is already available without additional spend. If not, report the platform blocker and wait for owner direction; do not silently substitute another provider or change the AI-via-ChatGPT-MCP requirement.


## Exact-head verification checkpoint — 2026-12-28
- The documentation update commit `52b654c58a571456e932507e71c9f0d338bfa748` was validated by GitHub Actions pull_request run #141 (`Project documentation validation`), conclusion `success`; the required docs/handoff job passed.
- PR #3 remains open, draft, unmerged and mergeable. Refresh the live head and exact-head Actions at the start of the next session.


## Current continuation — 2026-12-28: Sprint 2 prompt-library foundation
- Live GitHub refresh: main `555dbb24c43f7cce05e25fbd30eacb1d66ff85e1`; PR #3 remains draft/open/unmerged and mergeable at its latest refresh on `research/sprint-01-zero-budget-mcp-gate`, head `910498f42cb9d7de3ddcfb20b5c00c0ba19c7dc2`.
- Started Sprint 2 foundation in parallel with Sprint 1's unresolved production-access gate. New branch: `feat/sprint-02-prompt-library-foundation`; draft PR #4 targets PR #3's branch (stacked dependency), head at initial PR creation `5e282fb1cc180bdea62d7682ad9d3ad76aca16a2`. Do not merge either PR without explicit owner approval.
- Sprint 2 additions: prompt-library specification; evaluation rubric; run-record template; six distinct 2D style prompts (anime-inspired, Roblox-inspired, stickman, cartoon, cinematic illustration, tactile cut-out); six distinct 3D style prompts (anime-inspired, block-world, stickman, cartoon, cinematic, clay stop-motion); production prompts (character bible, environment bible, storyboard, shot generation, continuity review, audio plan, captions/localization, final QC); EN/FA/DE localization prompts; updated indexes, README and roadmap.
- Fresh read-only provider refresh: Higgsfield Free, 10 paid credits, Genjutsu free counter 0, Cameo 1, limited trial eligible but inactive and no unlimited-generation allowance. Runway Free with 0 credits; video/audio models are plan-gated. HeyGen Free; active public voices exist for English, Persian and German, but voice catalogue presence is not a free generation allowance; current rights evidence excludes Free outputs from monetized production.
- Higgsfield exposes audio model families (speech, music, SFX and dubbing), but this read-only listing did not establish zero-cost entitlement or exact audio prices. No audio generation was attempted.
- No generation jobs were submitted; no credits or trial were used. No publishing or merging occurred.
- Sprint 1 remains IN PROGRESS because a commercially usable USD 0 video generation route and full multi-shot cloud assembly are unverified. Sprint 2 prompt-library foundation is IN PROGRESS in parallel; this does not waive Sprint 1's production gate.
- Next: refresh exact PR #3 and #4 heads, review paths/mergeability/reviews, verify exact-head Actions. Then add prompt examples / model-neutral adapter guidance and a repeatable prompt evaluation test matrix. Keep production and publication gated.


## Sprint 2 continuation — 2026-12-28: prompt evaluation and pilot composition
- Added provider-neutral adapter guidance in `prompts/adapters/README.md`; it requires live schema, entitlement, cost, watermark and rights checks before any generation request.
- Added fixed text-only evaluation cases in `prompts/PROMPT_TEST_CASES.md` for 2D anime-inspired, 2D Roblox-inspired, stickman, 3D clay stop-motion, cinematic 3D and EN/FA/DE localization. These are desk-review cases; no generation was performed.
- Added two composed Zal/Simurgh prompt examples for shots 05 and 06 in `prompts/pilots/zal-simurgh/12-composed-prompt-examples.md`, using existing approved pilot prompts. These are text-only and do not authorize generation.
- Latest Sprint 2 branch head after these additions: `b50840b55288cc4900fda16383cdfc70deddf917`. Refresh PR #4 and exact-head Actions before reporting final validation.


## Final verification checkpoint — 2026-12-28
- Sprint 2 branch head before this final handoff sync: `304515ad4d507021ecca3f240f410c5097c20f35`.
- GitHub Actions push run #198 passed on exact SHA `304515ad4d507021ecca3f240f410c5097c20f35`; pull_request run #199 for the same SHA was still queued at the last status check.
- PR #4 is draft/open/unmerged and REST mergeability reports true; PR #3 is draft/open/unmerged and mergeable. No PR #4 reviews or inline review threads.
- PR #4 currently changes 39 files. No media generation, paid credits, trial activation, publishing or merging occurred.

## Sprint 2 prompt audit and workflow expansion — 2026-12-28
- Refreshed live main: `555dbb24c43f7cce05e25fbd30eacb1d66ff85e1`. PR #3 remains draft/open/unmerged at `910498f42cb9d7de3ddcfb20b5c00c0ba19c7dc2`; pull_request run #146 and push run #145 passed on that exact SHA.
- PR #4 remains draft/open/unmerged at its pre-session head `f397953ef85598c7c4a4b6a421e49eee16d2b4a0`; pull_request run #203 and push run #202 passed on that exact SHA. It is stacked on PR #3. Neither PR has review submissions or inline review threads; both are reported mergeable.
- Reviewed the prompt-library spec, rubric, six original test cases, all 12 style prompts, eight production prompts, three localization prompts, adapter guidance, composed pilot examples and prompt-run record.
- Style prompts have meaningful visual differentiation across linework, block geometry, minimalist gesture, graphic cartoon shape language, painterly composition, tactile cut-out, cel-inspired 3D, modular 3D, rigged stick figures, stylized 3D cartoon, cinematic spatial staging and clay miniature materials. Their main weakness was a lack of consistent output/continuity contract; this was documented in the audit rather than homogenizing their style language.
- Strengthened required inputs/output contracts in all eight production prompts and English/Persian localization prompts. Added a German output-contract update where present in the branch.
- Added five reusable provider-neutral workflow prompts: master creative brief, story-to-storyboard, storyboard-to-shot package, animation blocking/motion plan and production readiness checklist. Added workflow index and three text-only test cases.
- Sprint 1 generation gate remains blocked. No media jobs were submitted; no credits/trials spent; no publishing or merge.


## Text-only prompt desk review — 2026-12-28
- Added `docs/PROMPT_LIBRARY_DESK_REVIEW.md`, recording a structured text-only review of the 12 style prompts, eight production prompts, three localization prompts, five workflows, adapter guidance and run-record template.
- All 12 style prompts are now version 1.1 and include a style-specific output contract. The 2D paper/card cut-out direction is explicitly distinguished from 3D clay miniature construction; style prompts no longer imply provider support for rigging, editable assets or deterministic motion.
- Production and localization prompts now declare required inputs and testable deliverables. Text-only cases A–I cover style/task briefs, multilingual work, runtime/coverage, motion continuity and fail-closed production readiness.
- Scores in the desk-review report are editorial completeness scores only; no model output or actual media quality was evaluated.
- PR #4's final SHA and exact-head Actions must be refreshed after the final handoff update. PR #3 remains at `910498f42cb9d7de3ddcfb20b5c00c0ba19c7dc2`; no merge or publication is authorized.

## PR merges — 2026-12-28
- Owner explicitly authorized merging PR #3 and PR #4.
- PR #3 merged into main using a merge commit: `cb8d10421c489086abf1bd4f1d4a0d3a8b62e357`. Its head was `910498f42cb9d7de3ddcfb20b5c00c0ba19c7dc2`; push run #145 and pull_request run #146 both passed on that exact head.
- PR #4 was retargeted from the now-merged Sprint 1 branch to main, marked ready for review, and merged using a merge commit: `c60ff3cb07252436cfef1525fbde464ab9765023`. Its head was `0d4b235691f31ee61665586198814028eefabb48`; push run #257 and pull_request run #258 both passed on that exact head.
- Both PRs are closed and merged. Main is now at `c60ff3cb07252436cfef1525fbde464ab9765023`.
- Post-merge main push run #260 was queued at the time of this state update; verify it against the exact final main SHA before declaring the post-merge check green.
- No media generation, credit spend, trial activation or publishing occurred. Sprint 1's zero-budget commercially usable production gate remains unresolved.


## Sprint 3 — provider-independent production pipeline foundation (2026-12-31)
- Live repository refresh: main is `913d81d0e4af786f96d032d5f90a72715a1b7e67`. PRs #3 and #4 are merged; no open PRs or issues. Current post-merge main documentation validation run #263 passed on that exact SHA.
- Created branch `feat/sprint-03-continuity-and-localization-pipeline` from that main SHA.
- Added reusable `production/templates/SHOT_CONTINUITY_LEDGER.md`: stable entity/shot IDs, explicit start/end states, spatial and temporal bridges, lighting/audio continuity, change history and observed-output review gates.
- Added `stories/pilots/zal-simurgh/EPISODE_001_CONTINUITY.md` as a planning-only seed for the approved eight-shot storyboard. It records critical cut-to-cut checks and leaves unapproved designs, timings and assets pending.
- Added `prompts/workflows/narration-subtitle-timing.md`: language-specific narration segmentation, shot-aligned timing, subtitle readability, WebVTT/SRT output, Persian RTL/bidi and German/Persian native review gates.
- Added `production/templates/ASSET_PROVENANCE_REGISTER.md`: stable asset IDs, parent lineage, prompts, provider/model/job metadata, costs, rights, attribution, approvals and export manifests.
- These are planning and traceability artifacts only. No media generation, speech synthesis, rendering, paid credit use, trial activation or publishing occurred.
- Sprint 1 production gate remains blocked: no complete commercially usable USD 0 MCP generation path or multi-shot episode assembly has been verified. Existing provider snapshots are historical and must be refreshed read-only when the owner connects/requests providers.
- PR #3 merge commit: `cb8d10421c489086abf1bd4f1d4a0d3a8b62e357`; PR #4 merge commit: `c60ff3cb07252436cfef1525fbde464ab9765023`.
- Main post-merge docs run #263: success on `913d81d0e4af786f96d032d5f90a72715a1b7e67`. Sprint 3 branch exact-head checks must be verified before review/merge.

- Added `stories/pilots/zal-simurgh/EPISODE_001_NARRATION_TIMING.md`: eight provisional 9-second narration units (72-second planning runtime) with English source, Persian and German draft adaptations, plus SRT drafts for all three languages. Timing is editorial only; cue NAR-005 is flagged as potentially too dense, German Simurgh grammatical gender and native-language QA remain unresolved, and no audio/player QA occurred.

## Sprint 3 PR checkpoint — 2026-12-31
- Draft PR #5 is open: https://github.com/amirali4602/animated-story-studio/pull/5. It targets main and is not merged. No review submissions or inline review threads were present at the checkpoint.
- PR #5 changes 11 files (625 additions, 0 deletions): PROJECT_STATE.md, README.md, ROADMAP.md, TODO.md, production/templates/ASSET_PROVENANCE_REGISTER.md, production/templates/SHOT_CONTINUITY_LEDGER.md, prompts/NEXT_STEP.md, prompts/workflows/README.md, prompts/workflows/narration-subtitle-timing.md, stories/pilots/zal-simurgh/EPISODE_001_CONTINUITY.md and stories/pilots/zal-simurgh/EPISODE_001_NARRATION_TIMING.md.
- PR head at checkpoint: `f7fb078b77edbe1f67e4677fe0e94f60e9a18edd`; push run #278 passed on that exact SHA. Pull_request run #279 was queued on that exact SHA and must be refreshed before claiming full PR validation.
- PR reports mergeable=true, mergeable_state=unstable while checks run. Keep draft; no merge approval has been given.

## Final Sprint 3 verification — 2026-12-31
- PR #5 head: `24996e44068d15fefbcbe0bb5e9f8cff453cd867`; base main: `913d81d0e4af786f96d032d5f90a72715a1b7e67`.
- GitHub Actions push run #282 and pull_request run #283 both completed successfully on that exact head SHA.
- PR #5 remains open and draft, unmerged; GitHub reports mergeable=true / mergeable_state=clean. No review submissions or inline review threads were present at final review.
- 11 changed paths; 658 additions, 0 deletions. No generation, synthesis, rendering, credit spend, trial activation or publishing.
- Owner approval is still required before merge.

- Markdown link audit: 35 relative links across the 13 PR-changed files resolved against the branch tree; three incorrect cross-directory paths were fixed. Re-run after any further edits.


## Editorial follow-through — 2026-12-31
- [x] Read through the EN/FA/DE narration cue text without generating audio; preserve provisional timing status.
- [x] Make German Simurgh grammatical agreement internally consistent in cue 5 and its SRT; native review remains pending.
- [x] Restore the mountain-wind detail omitted from German subtitle cue 7.
- [ ] Confirm German grammatical-gender choice and Persian wording with native reviewers.
- [ ] Re-time dense narration and subtitle cues only after an approved, verified lawful audio workflow and native review; no audio/player QA is claimed.
- [x] Refresh this state record with the exact Sprint 3 branch head and successful exact-head Actions evidence.

- Latest editorial follow-through: German Simurgh agreement in cue 5 was made internally consistent, German subtitle cue 7 restored the mountain-wind detail, and cue 5 remains flagged as too dense for its provisional nine-second estimate. Native review and player QA remain pending.


## Episode 001 batch preflight — 2026-12-31
- [x] Apply the provider-neutral batch-manifest workflow to all eight shot prompts and the continuity seed.
- [x] Create an episode-level dependency plan and per-shot manifest with primary action, continuity handoffs and known dependencies.
- [x] Record missing character/environment reference versions, shot handoffs, camera/motion details, technical output fields and subtitle/audio requirements as unresolved rather than inventing values.
- [x] Fail closed on provider schema, exact USD 0 entitlement, retry-inclusive cost, commercial rights, watermark/export and full multi-shot assembly; no execution approval.
- [ ] Complete original character/environment design bibles and detailed per-shot packages before provider mapping.


## Batch manifest link and status audit — 2026-12-31
- Audited 52 relative Markdown links across all 15 current PR-changed files against the live branch tree; zero broken relative links.
- Latest verified branch head before the final handoff/state synchronization: `7eada711b964c1d2aa1bcebf3d63b2dca482b8db`; exact-head push #363 and pull_request #364 both passed.
- PR #5 remains open/draft/unmerged; latest refresh reports 15 changed paths, 1,627 additions, 17 deletions, no reviews/threads. Recheck mergeability after latest CI and final docs commit.

- Final exact-head verification: run #363 (push) and #364 (pull_request) both succeeded on `7eada711b964c1d2aa1bcebf3d63b2dca482b8db`. This is the verified pre-handoff baseline; recheck after any further commit.
\n\n## Character, environment and shot package foundation — 2026-12-31\n- Added canonical text-only character bibles for Zal (newborn/young child) and the Simurgh, plus a three-location environment bible for palace, Alborz pass/ledge and high nest. These are proposed canon, not approved generated reference sheets.\n- Added reusable self-contained shot-package detailing workflow and expanded all eight pilot shots into explicit start/action/end states, camera proposals, continuity locks, pass criteria and unresolved inputs.\n- Linked the new bibles and shot packages from the continuity ledger, batch manifest, workflow index and project overview.\n- All reference images remain NOT CREATED / NOT APPROVED. Father design, exact reference views, technical output settings, provider schema, USD 0 entitlement, retry-inclusive cost, commercial rights, export restrictions and full multi-shot cloud assembly remain unresolved. Every shot remains BLOCKED.\n- No image/video/audio/3D generation, synthesis, rendering, job submission, credit spend, trial activation, upload, publishing or merge occurred.\n- PR #5 remains draft/open/unmerged; explicit owner approval is required before merge.\n

## CI repair and exact-head verification — 2026-12-31
- The documentation validator initially failed because the replacement continuation prompt omitted three exact required marker strings. Restored the required markers; no validator code was weakened.
- Push run #388 and pull_request run #387 both succeeded on `a13dc5bf1c250fc287631209f8abd18119d16098`.
- Final state/TODO/continuation synchronization below will create a newer SHA and must receive its own exact-head Actions verification.


## Editorial continuity and deterministic planning checks — 2026-12-31
- Added [CHAR-FATHER v1.0](prompts/pilots/zal-simurgh/16-father-character-bible.md) as proposed text-only canon, because the father is a required character in SH-002–SH-004. His face/costume remain unapproved; blocking and safe infant carry are explicit.
- Added [PROP-WRAP v1.0](prompts/pilots/zal-simurgh/17-infant-wrap-prop-bible.md), defining a continuous, non-compressive swaddle prop, visible airway and secure support from SH-001–SH-006. The design is proposed, not approved.
- Revised shot packages to resolve SH-002→SH-003 carry handoff, SH-003→SH-004 ledge arrival, SH-004→SH-005 infant/support continuity, and SH-006→SH-007 continuous flight to nest. Explicitly mark the child growth as a deliberate time discontinuity.
- Added [shot package validation workflow](prompts/workflows/shot-package-validation.md) with 14 deterministic planning acceptance cases covering phase coverage, entity references, handoffs, infant safety and blocked production gates. It is not media QA.
- Every shot remains BLOCKED. No visual reference generated/approved; provider, exact cost, commercial rights, export and multi-shot assembly remain unresolved.
- PR #5 remains draft/open/unmerged; no merge approval. No media generation, synthesis, rendering, job submission, credits, trial, upload or publishing occurred.
- At session start, push #393 and pull_request #394 both passed on `3372500d00eec648c39d580dbb5c02c76957e163`. New commits after that checkpoint require fresh exact-head Actions.


## Final editorial validation checkpoint — 2026-12-31
- Manually checked the eight shot-package action-phase splits: each sequence is ordered, contiguous and spans 0–100% (the workflow's phase coverage case). This is a document-level review, not an automated parser or media QA.
- Reviewed the explicit handoff fixes: SH-002→003 continuous supported carry; SH-003→004 same ledge/landmarks/weather; SH-004→005 same supported infant position; SH-006→007 continuous supported flight into nest; SH-007→008 deliberate growth/time jump with preserved identity and geography.
- Added CHAR-FATHER and PROP-WRAP design/prop bibles and 14 deterministic planning acceptance cases. Owner approval and visual references remain pending.
- New file links were checked against the exact target paths created/updated in this session. A full repository-wide relative-link audit was not completed.
- Push run #53029050299 and pull_request run #53029056278 both passed on exact head `7ee76ee45d69cb9bd816aeaf9b24768a40f6c0d5`; the final state/handoff commits require another exact-head check.


## Editorial audit continuation — 2027-01-01
- [x] Refresh live main, PR #5, branch, reviews, threads and Actions; PR #5 remains open/draft/unmerged and mergeable. No review submissions or inline threads.
- [x] Audit relative Markdown links in all 23 PR-changed files against the exact branch tree: 91 relative links checked; all targets exist.
- [x] Repair literal escaped-newline artifacts in the shot-package and batch-manifest Markdown files.
- [x] Clarify SH-007 action phases so continuous flight from the ledge, nest arrival, supported placement and seasonal growth are separately observable.
- [x] Correct narration cue-to-shot alignment across the EN/FA/DE cue matrix and SRT drafts; all eight cues now map to the corresponding storyboard beat.
- [ ] Review NAR-008 cue density, subtitle-safe area and actual player QA after lawful approved export is available; native Persian/German review remains pending.
- [ ] Verify exact-head push and pull_request Actions on the final branch head after this state synchronization before any status claim.
- [ ] Keep PR #5 draft/unmerged until explicit owner approval; all shots/batch remain BLOCKED.

- [x] Re-align the eight EN/FA/DE narration cues and all three SRT drafts to the storyboard beats; NAR-008 remains flagged as dense and all timing remains provisional.


## Entity and shot validation continuation — 2027-01-01
- [x] Reconciled the continuity ledger's canonical entity table with every versioned entity used in the shot packages: CHAR-ZAL / ZAL-NB / ZAL-CH, CHAR-FATHER, CHAR-SIMURGH, PROP-WRAP, ENV-EP001 and ENV-PALACE / ENV-ALBORZ / ENV-NEST.
- [x] Replaced the stale continuity statement that no narration cue IDs exist; NAR-001–NAR-008 are now mapped to SH-001–SH-008 and the EN/FA/DE draft tracks.
- [x] Reviewed V-01 through V-14 in the shot-package validation workflow. All pass as text-only planning checks; phase ranges were programmatically checked and adjacent handoffs were manually compared. No generated-media QA is implied.
- [x] Made infant airway, non-compressive wrap, continuous head/body support and stable sheltered surface requirements explicit in the shared shot-package constraints.
- [ ] Recheck NAR-008 density, native Persian/German adaptations and actual subtitle safe-area/player behaviour when lawful approved media/export is available.
- [ ] Verify exact-head Actions after the current documentation commits; PR #5 remains draft/unmerged.

- [x] Follow-up SH-007 continuity check: newborn Zal and PROP-WRAP persist through flight and safe nest placement; ENV-ALBORZ remains the opening geography before ENV-NEST is revealed; wrap disappears only across the explicit growth/time transition. Updated shot package, continuity ledger and batch manifest together.

- [x] Final implementation checkpoint before this state-record commit: PR #5 head `1f333ba9ef5afeabd2e7c9e122cf6a2de1d2aedc`; push #53039935223 and pull_request #53039940774 both passed on that exact SHA. The present state-record commit will require another exact-head check.
