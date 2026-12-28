# Project State

**Updated:** 2026-12-28  
**Repository:** https://github.com/amirali4602/animated-story-studio  
**Default branch:** `main`  
**Latest verified main commit at session start:** `9789b514fa6b2dd10a003d16c56a45c7f3419ebb`  
**Current work branch:** `research/sprint-01-acceptance-evidence`  
**Open draft PR:** [#2 — verify Zal source and add project documentation CI](https://github.com/amirali4602/animated-story-studio/pull/2)  
**Current sprint:** Sprint 1 — Research and Creative System  
**Status:** **IN PROGRESS — owner clarified that all animation/video generation must use cloud AI tools connected to ChatGPT through MCP; local animation/rendering is not a required workflow.**

## Live repository state
- PR #1 “docs: Sprint 1 research and zero-budget pilot workflow” merged on 2026-12-28 at 06:46:30Z.
- Merge commit: `9789b514fa6b2dd10a003d16c56a45c7f3419ebb`.
- Branches observed: `main`, `research/sprint-01-creative-system`, and the current evidence branch.
- No open issues were returned.
- The documentation-integrity GitHub Actions workflow is active. Run #26 failed on `200e0b70580f1c0aa483cdb00d16b04a9037d0eb` because the handoff heading did not match the validator's required marker; the prompt heading was corrected. Run #28 passed on `756cad5d8ff26e7829c5a600718e22777faa282b`; after final state/prompt updates, run #32 also passed on exact current commit `bb2fae078fdfd427cda228f9cdc892a7f50d5fa4` (job: Required docs and handoff prompt). Verify again after any subsequent doc updates.
- PR #1 changed seven files and was merged by the owner. Its source branch remains visible.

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
- Top pilot candidate remains Zal and the Simurgh. Proposed format: 60–90 seconds, vertical 9:16, original-prose 2.5D storybook/cut-out animation, separate EN/FA/DE scripts and subtitles. This is a recommendation, not owner approval.
- YouTube's expanded YPP includes Germany at country-list level; the owner's actual channel country/account eligibility is unknown. Instagram eligibility depends on residence, product availability and account standing; verify in Professional Dashboard.
- Audience classification remains undecided (general audience vs child-directed).

## Sprint 1 acceptance gates
- [x] Cross-check the Persian Zal source against the historical Atkinson scan and scholarly references; document corrected edition metadata and conditional rights assessment.
- [x] Record the owner's cloud AI/MCP-only animation-generation requirement and document connected provider capabilities and limitations.
- [ ] Verify actual YouTube channel country and Instagram professional-account country/residence and in-account monetization eligibility.
- [ ] Confirm intended audience classification and owner approval of pilot story/style.
- [ ] Verify the documentation-integrity GitHub Actions run against the exact final PR head.
- [ ] Verify commercial-capable zero-budget MCP generation path and cloud assembly feasibility before pilot production.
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
