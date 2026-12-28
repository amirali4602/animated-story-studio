# Research and Tool Evidence Register

Last reviewed: 2026-12-28. Detailed findings, official links and open gaps are in [SPRINT_1_RESEARCH.md](SPRINT_1_RESEARCH.md).

## Current evidence state (2026-12-28)

- **Atkinson source correction:** the directly checked Routledge scan is catalogued as 1892, not 1900. Its title page names James Atkinson as translator and Rev. J. A. Atkinson as editor. The chapter was cross-checked against the Persian *Shahnameh* Manuchehr section 2 on Ganjoor and the scholarly Encyclopaedia Iranica Simorgh entry. See the dedicated rights record at [stories/sources/zal-simurgh-rights.md](../stories/sources/zal-simurgh-rights.md).
- **DaVinci Resolve:** current support catalogue lists Resolve 21 releases; hardware fit is still unverified because the public download page did not expose a complete current RAM/CPU/GPU/VRAM specification and the user's PC specs are not yet known. Kdenlive remains default.
- **YouTube:** Germany is listed for the expanded YPP, but the owner's actual channel country and account/payment eligibility are not known. No account-specific eligibility claim is made.
- **Instagram:** monetization requires residence in an eligible country for the specific product and an established compliant account; the actual account's Professional Dashboard remains authoritative.
- **Audience:** pilot classification remains undecided (general audience vs child-directed).
- **GitHub CI:** a standard-library Python documentation-integrity workflow is present in PR #2 and active; GitHub has returned no run or status for the current PR head, so no CI result is claimed.

## Live connected-account snapshot (2026-12-27)

| Tool | Connected status | Current account/workspace state | Decision |
|---|---|---|---|
| Higgsfield | Connected | Free plan, 10 credits; limited free-generation counters; eligible for MCP limited trial but no trial active | Not a general video generation budget. Watermark may appear; terms permit commercial use but allow model training on submitted content. Do not start trial without approval. |
| Runway | Connected | Free plan, 0 credits in connected workspace | Not currently usable for generation. Official Free page describes a one-time 125-credit allocation generally, but that is not present in the connected workspace reading. Free videos carry watermark. Commercial output use permitted by Runway. |
| HeyGen | Connected | Free plan; 1 video, 1 Video Agent, 1 digital-twin allowance remaining; reset 2026-12-31T23:59:59Z | Free output restricted to personal/non-commercial use; exclude from monetized pilot. |
| DaVinci Resolve | Not an account connection; candidate editor | Current Resolve 21 support catalogue; Windows minimum OS page says Windows 10 Creators Update; full hardware fit unknown | Do not select until user's hardware is checked. |
| Blender | Candidate local software | Free software; 3D plus Grease Pencil 2D | Recommended core production tool; verify add-on/asset licenses individually. |
| OpenToonz / Krita | Candidate local software | Dedicated 2D / frame-by-frame tools; free/open source | Use for hand-drawn or 2D scenes; asset licenses still separate. |
| Kdenlive / Shotcut | Candidate local software | Free/open-source editing; commercial use of the software permitted by their licenses | Recommended editing options; Kdenlive remains default editor. |
| Roblox Studio | Candidate local software | Free Windows/Mac app with built-in rig animation | Best for Roblox-specific 3D; audit all game/Marketplace/IP assets. |

## Historical notes

Prior bootstrap notes about Runway 125 credits and Higgsfield free access were not account-verified at that time. The 2026-12-27 connected-account checks supersede those historical notes. Do not confuse published default free-plan allowances with the user's current workspace balance.

## Research method

For each finding record exact claim, official URL, check date, account/region context, limitations, uncertainty and decision. Free access does not imply commercial permission. Recheck terms before each production/publishing batch.

## Sprint 1 report

See [docs/SPRINT_1_RESEARCH.md](SPRINT_1_RESEARCH.md) for official terms, style pipeline comparisons, platform policies, story-source audit, ranked candidates, multilingual continuity and zero-budget pilot workflow.


## AI-first MCP production architecture — 2026-12-28

The owner clarified that animation/video generation must be performed by cloud AI tools connected to ChatGPT through MCP, not by software running on the owner's PC. This supersedes the earlier local-software-first production recommendation. See [AI_GENERATION_ARCHITECTURE.md](AI_GENERATION_ARCHITECTURE.md) for the architecture and complete capability boundaries.

### Live MCP connector check — 2026-12-28

- **Higgsfield:** authenticated MCP connection. Live video model catalogue includes Seedance 2.6 as default, Kling 4.5 Preview, MAGI-2, Muse Video 2.0 and other providers/models. Free-generation counters currently expose one Genjutsu/motion-control group use and one Cameo use; these are feature-specific and do not establish a general text-to-video allowance. Do not start a trial or paid generation without owner approval.
- **Runway:** authenticated MCP connection, personal workspace on Free plan, 0 plan credits and 0 purchased credits. Live account discovery returned no available video models on the current plan; video generation is plan-gated. Keep integration but do not assume current generation access.
- **HeyGen:** authenticated MCP connection, Free plan. Current profile response did not expose a usable credit balance. The previously checked Free terms restrict output to personal/non-commercial use, so do not use Free outputs in monetized publishing.
- MCP tools exposed by the connected services include image/video/audio/3D generation and, depending on provider, video editing, stitching, captions and localization. Each operation still requires current model/account verification.

### Decision

Cloud AI generation through MCP is now a permanent project requirement. Local animation/rendering software is not a required dependency. Prefer cloud editing and assembly through MCP; if unsupported by connected tools, explain the gap and ask before recommending local tools or paid alternatives. No paid plans, credits, generations or trials without explicit owner approval.
