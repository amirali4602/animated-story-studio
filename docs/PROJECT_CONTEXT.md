# Project Context

## Mission and scope
Create a reusable studio workflow for animated story videos for YouTube and Instagram, including Roblox storytelling. Support 2D and 3D and distinct directions: anime-inspired, Roblox, stickman, cartoon, cinematic and clay/stop-motion. Languages: English, Persian and German. Budget: USD 0 until explicitly changed.

## Creative production system — AI-first and MCP-operated
See `docs/AI_GENERATION_ARCHITECTURE.md` for the permanent production architecture and `docs/SPRINT_1_RESEARCH.md` for earlier tool research.
- All animation and video generation must use cloud AI services connected to ChatGPT through MCP. The owner must not need to animate or render on the local PC.
- ChatGPT handles creative direction, story/shot design, prompt construction, reference planning, connected generation, review and iteration.
- Connected providers currently include Higgsfield, Runway and HeyGen. Their model availability, account balances, free-tier restrictions and commercial terms differ; connected does not mean usable at no cost.
- Cloud video editing, stitching, captioning and localization are preferred when supported by a connected MCP tool. Do not silently substitute local software if cloud assembly is unavailable; explain the gap and ask first.
- Blender, OpenToonz, Krita, Roblox Studio, Kdenlive and DaVinci Resolve are not required production dependencies. They may only be optional alternatives if the owner approves.
- Roblox-inspired AI animation is distinct from actual Roblox gameplay capture; use authorized footage/assets if gameplay is specifically required.

## Pilot candidate and format
- Candidate #1: Zal and the Simurgh, based on Ferdowsi's Shahnameh and the 1900 James Atkinson translation. Source transcription needs scan/Persian cross-check and a completed rights record before scripting/publishing.
- Pilot proposal: 60–90 seconds, vertical 9:16, 2.5D storybook/cut-out style; original prose; language-neutral beat sheet; separate EN/FA/DE scripts, narration and subtitles.
- This is a recommendation, not owner approval. Do not start production or publish until the owner accepts the story/style and the rights gate passes.

## Multilingual continuity
Maintain a canonical beat sheet plus separate localized scripts. Use stable IDs for characters, scenes, shots, props and environments. Store character model sheets, proportions, palette, costume, expressions, environment layout, shot direction, event timeline, name pronunciation, localized glossary and asset provenance. Localize idioms and timing, not just literal wording. Review Persian RTL subtitles and mixed-script names.

## Directory blueprint
Repository folders: docs; prompts (styles/2d, styles/3d, production, localization); stories (sources, episodes); production (preproduction, assets, projects, exports); publishing (youtube, instagram); templates. Git does not preserve empty folders; README placeholders are used.

## Initial catalogue
Rostam's Seven Labours and other Shahnameh episodes; One Thousand and One Nights; stories and traditions associated with Rumi, Hafez, Saadi, Attar, Nezami and Ferdowsi. These are research leads, not blanket permission. Modern translations, adaptations, illustrations, recordings and performances may be protected.

## Conventions
One reusable prompt per file. Keep prompts modular. Record exact story edition/translation and rights status. Keep source media, generated assets, editable projects and exports distinct. Never commit credentials or unlicensed media. Record evidence URL, access date, account/region context and uncertainty. Recheck current platform terms before publishing.
