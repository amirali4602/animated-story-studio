# Project State

**Updated:** 2026-12-27  
**Repository:** https://github.com/amirali4602/animated-story-studio  
**Default branch:** `main`  
**Current work branch:** `research/sprint-01-creative-system`  
**Pull request:** [#1 — Sprint 1 research and zero-budget pilot workflow](https://github.com/amirali4602/animated-story-studio/pull/1)  
**Current sprint:** Sprint 1 — Research and Creative System  
**Status:** **IN PROGRESS — research pass recorded in draft PR #1; final acceptance gates remain open.**

## Live repository baseline (refreshed 2026-12-27)
- Default branch: `main`.
- Latest main commit at session start: `0265633b534dcfd972c39109cbdfa56392ace2b8`.
- Repository was public; one branch (`main`) existed before this work; no open issues or pull requests.
- No GitHub Actions workflow runs or published releases were returned. No CI workflow is configured/verified in this snapshot.
- Recursive tree at the baseline was complete (`truncated=false`) and included the expected foundation docs, story catalogue, templates and prompt/production/publishing folders.
- Sprint 0 foundation is complete. Existing project rules and permanent next-session handoff requirement remain in force.

## Project decisions and permanent constraints
- Support 2D and 3D.
- Style directions: anime-inspired, Roblox, stickman, cartoon, cinematic, clay/stop-motion.
- Platforms: YouTube and Instagram.
- Languages: English, Persian and German.
- Budget: USD 0 unless explicitly changed by the owner.
- No paid subscriptions, purchases or paid generation without explicit approval.
- Keep every reusable prompt in a separate file.
- Preserve research and evidence in GitHub.
- Never invent tool capabilities, free credits, pricing, availability or copyright permissions.
- Every work session must finish with a complete, ready-to-copy next-session prompt in both `prompts/NEXT_STEP.md` and the final response.

## Sprint 1 research snapshot
See `docs/SPRINT_1_RESEARCH.md` and `docs/RESEARCH.md`.
- Higgsfield connected: Free plan, 10 credits; limited free-generation counters; MCP limited trial eligible but not active. No trial started.
- Runway connected: Free plan, workspace reports 0 credits. Official Free plan page describes a one-time 125-credit allocation, but that is not present in the connected workspace reading.
- HeyGen connected: Free plan; account reports 1 remaining video, 1 Video Agent and 1 digital-twin allowance. Official terms restrict Free output to personal/non-commercial use; excluded from monetized pilot.
- Zero-budget production recommendation: Blender (3D and Grease Pencil 2D), OpenToonz/Krita (2D), Kdenlive/Shotcut (editing); Roblox Studio for Roblox-specific 3D.
- Top pilot story candidate: Zal and the Simurgh, based on the Shahnameh. The 1900 Atkinson translation is a promising public-domain source, but the online transcription needs verification against the scan and Persian text before script approval.
- Recommended pilot format: 60–90 seconds, vertical 9:16, one canonical beat sheet, separate English/Persian/German scripts, narration and subtitles; original-prose adaptation.
- YouTube and Meta AI disclosure, child-directed content and monetization policies are recorded in the research doc.

## Sprint 1 acceptance gates still open
- [ ] Check DaVinci Resolve hardware requirements against the user's actual machine.
- [ ] Verify the Atkinson source scan and Persian original; complete the story rights record.
- [ ] Verify country/account-specific YouTube YPP and Instagram monetization eligibility.
- [ ] Choose intended audience classification and secure owner approval for pilot story/style.
- [ ] Finish the remaining research gaps and record evidence before marking Sprint 1 complete.

## Pull request and verification
- Draft PR #1: https://github.com/amirali4602/animated-story-studio/pull/1
- Branch: `research/sprint-01-creative-system`.
- PR opened from base `main` at `0265633b534dcfd972c39109cbdfa56392ace2b8`.
- PR creation snapshot: head `060d5ae82b4050e498c65fe580cd679dec6880e8`, 7 commits, 7 changed files.
- No Actions workflow run is claimed; repository returned no runs.
- PR is intentionally unmerged. Do not merge without explicit owner approval.
- Refresh the live PR head SHA and changed paths before continuing; this state document itself is included in a subsequent update commit.

## Mandatory end-of-session handoff
**Every ChatGPT work session MUST finish with a complete, ready-to-copy next-action prompt for the next ChatGPT session.**
- Update `prompts/NEXT_STEP.md` with repository, exact status, next authorized task, first checks, constraints and acceptance criteria.
- Include the prompt in the final response in a copyable code block.
- Update `PROJECT_STATE.md`, `TODO.md` and `prompts/NEXT_STEP.md` every session; update `docs/CHATGPT_HANDOFF.md` whenever project rules change.
- Verify the prompt exists and is current before ending. A summary or offer to continue is not sufficient.
- If interrupted, include a truthful continuation prompt with the blocker and safe next step.
