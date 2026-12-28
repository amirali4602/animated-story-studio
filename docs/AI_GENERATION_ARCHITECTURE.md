# AI-First Generation Architecture

**Decision:** Animation and video generation must happen through cloud AI services that are connected to ChatGPT via MCP. The user's PC must not be a required rendering or animation workstation.

## 1. Non-negotiable production principle

- ChatGPT is the creative director and workflow orchestrator: research, story development, shot planning, prompt design, reference planning, generation calls, review, iteration and documentation.
- Actual image, video, audio and 3D generation is delegated to connected cloud AI tools through their MCP actions.
- Do not require the owner to install or operate Blender, OpenToonz, Krita, Roblox Studio, DaVinci Resolve, Kdenlive or other local creative software to produce an episode.
- Cloud editing/assembly is preferred when a connected MCP tool supports it. If no connected tool can assemble the deliverables, explain the gap and ask before proposing any local editor or paid cloud service.
- Local software may be mentioned only as an optional fallback, never as the default or a hidden requirement.

## 2. Connected MCP capability snapshot — 2026-12-28

This is a live connector snapshot, not a promise that every model is included in the user's free plan. Recheck account balance, model access, export limits, terms and commercial rights immediately before each generation batch.

| Service | MCP capabilities exposed to ChatGPT | Live account/access finding | Current decision |
|---|---|---|---|
| Higgsfield | Image, video, audio and 3D generation; model discovery; cost estimates; generation status; media library; presets and canvas workflows | Connected. Video model catalogue includes Seedance 2.6 as default, Kling 4.5 Preview, MAGI-2, Muse Video 2.0 and other models. The completed Genjutsu/motion-control free attempt counter is now 0; Cameo has 1 remaining. These are feature-specific, not a general text-to-video allowance. The current balance exposes no general video free-generation allowance; the limited trial is eligible but inactive. | Primary candidate for cloud video and image generation, but inspect the exact model's access, cost, terms and output restrictions first. Do not start a trial or paid generation without explicit approval. |
| Runway | Image/video/3D generation, video editing, multishot, audio, speech, captions, stitching, upscaling and workflow tools | Connected, Free plan, 0 credits. Live account discovery reports no available video models on this plan; video generation is gated. | Keep integrated as a future provider; not a current zero-budget video-generation route. Do not upgrade or buy credits without approval. |
| HeyGen | Text-to-video, image-to-video, reference-to-video, avatar/studio video, speech, translation and upscaling | Connected, Free plan. Current profile response did not expose a usable credit balance. Previously verified Free terms restrict output to personal/non-commercial use. | Useful for tests and non-commercial experiments only unless current plan/terms explicitly grant commercial rights. Exclude Free output from monetized publishing. |

### Important evidence distinctions

- A connected MCP tool means ChatGPT can invoke the integration; it does not mean the user's current plan can run every model.
- A model appearing in a catalogue does not establish that the account can use it.
- A free-generation counter is feature-specific. Do not treat it as a general video credit.
- A zero-credit workspace or plan-gated model is unavailable for current zero-budget production.
- Never start a paid plan, paid generation, trial, top-up or subscription without explicit owner approval.
- Never upload private, confidential or sensitive media without checking the provider's data-use and training terms and obtaining owner approval where appropriate.

## 3. Cloud-first episode pipeline

1. **Creative brief:** ChatGPT prepares premise, audience, duration, language, tone and visual target.
2. **Story and rights gate:** verify source, original adaptation boundaries and asset provenance before generation.
3. **Continuity bible:** define character IDs, silhouettes, faces, costume, palette, scale, props, environments, camera language and negative constraints.
4. **Reference creation:** use a connected MCP image model to generate original character sheets, environment keys and approved shot references. Keep approved references in the provider library and project asset register.
5. **Shot generation:** use connected MCP video models for text-to-video, image-to-video, reference-to-video, multi-shot or motion transfer according to the actual model's supported inputs.
6. **Iteration:** inspect outputs, record failures and adjust prompts/references. Prefer a small number of deliberate shots over uncontrolled bulk generation.
7. **Audio:** use connected MCP speech, music and sound-effect tools only after checking language quality, plan limits, rights and commercial-use terms. Original narration may be generated or recorded with a suitable cloud workflow.
8. **Assembly and localization:** use connected cloud video editing/stitching/captioning tools where available. Produce separate English, Persian and German audio/subtitle versions; check Persian RTL and pronunciation.
9. **Quality control:** review continuity, motion, lip-sync, text artifacts, audio, rights, disclosure, audience classification, aspect ratio and export quality.
10. **Delivery:** save source prompts, model IDs, generation job IDs, approved reference IDs, outputs, terms snapshot and final export links in the project record.

## 4. Style coverage

The style names are creative targets, not guaranteed model capabilities. Select models by current evidence and test with approved references.

- **Anime-inspired 2D:** use a model whose current catalogue and samples support anime illustration and temporal consistency; use reference images for character design.
- **Roblox-inspired:** generate a Roblox-like blocky 3D aesthetic with original characters/assets. Do not imply that AI video generation is Roblox Studio gameplay capture. If actual gameplay is required, obtain authorized source footage and process it through connected cloud tools where supported.
- **Stickman:** use simple high-contrast reference sheets and image-to-video/motion-reference workflows.
- **Cartoon:** use stable character reference images, repeatable style descriptors and shot-level generation.
- **Cinematic 3D:** use models with strong reference-video/image control, camera and motion support.
- **Clay/stop-motion:** request tactile clay materials, handcrafted sets and deliberate stepped motion; inspect temporal consistency.
- **3D assets:** MCP 3D model generation can create assets, but a 3D asset is not itself a finished animation. Verify rigging/animation support before depending on it.

## 5. Cost and generation controls

Before a generation batch:
- Read the connected account's live plan and balance.
- Read model availability and model-specific parameters.
- Estimate costs using the provider's official MCP estimate action when available.
- State the number of generations, durations, resolution and total expected charge.
- For any non-zero charge, stop and obtain explicit owner approval before submission.
- If the service reports free use, verify that it is genuinely free for the selected feature and not a trial or paid-plan capability.
- Record watermark, output resolution, maximum duration, concurrency, queue and download/export limits.
- Do not generate alternative takes automatically after a failure or ambiguous result if the provider's tool rules require renewed consent.

## 6. Commercial and platform rights

For each provider/model, record:
- provider and exact model/version;
- plan at generation time;
- commercial-use permission and any restrictions;
- watermark and attribution rules;
- input retention/training use and privacy implications;
- output ownership/license language;
- territory, account and publication limitations;
- generation date and relevant terms URL.

A provider's general commercial-use statement does not override restrictions of a specific free tier, model, input asset or jurisdiction. If terms are ambiguous, mark the output not cleared for monetized publication.

## 7. Current implementation boundary

The project repository stores prompts, references/provenance metadata, story/shot specifications, generation logs, review decisions, subtitle/script masters and links to cloud outputs. Do not commit credentials, private tokens or large generated media unless explicitly approved and appropriate.

**Acceptance test:** a future pilot must be creatable from ChatGPT using connected MCP tools, without requiring the owner to animate or render locally. If the available free account cannot generate a commercially usable pilot, document the blocker and wait for owner direction rather than silently switching to local software or paid services.


## Live account recheck — 2026-12-28 (after PR #2 merge)

See [Sprint 1 Acceptance Evidence](SPRINT_1_ACCEPTANCE_EVIDENCE.md) for the full evidence and official links. Key corrections to the earlier provider snapshot:
- Higgsfield Free balance is **10 credits**. A price-only quote for one 4-second, 720p, 9:16 Seedance 2.6 text-to-video shot returned **28 credits**. The two remaining free counters are feature-specific motion-control and Cameo attempts, not general text-to-video. A limited trial is eligible but inactive and must not be started without approval.
- Higgsfield Editing Room's timeline renderer is described in the connected MCP tool as a no-cost MP4 assembly route for up to 200 clips, with optional audio. This is a promising cloud assembly capability but has not been tested with episode media.
- Runway Free has 0 credits and no available video-generation models in the connected workspace.
- HeyGen Free has a remaining video allowance, but Free Plan outputs are licensed only for personal, non-commercial and internal evaluation use under current Terms §3(c), so they are not acceptable for monetized pilot content.
- **Decision:** no complete, commercially usable, zero-budget MCP generation + assembly path is currently verified. Keep Sprint 1 open; do not generate media or spend credits until the owner approves a route and pilot.


### Fresh account recheck — 2026-12-28
- **Higgsfield:** Free plan, 10 paid credits; Genjutsu/motion-control counter 0; Cameo counter 1; limited trial eligible but inactive; no general free video allowance. Do not spend credits or activate the trial.
- **Runway:** connected and authenticated; model availability is fresh/known, but available video-generation, video-reference, video-edit and motion-model lists are empty. The video model catalogue marks generation models as Standard-plan required. No free video generation route in the current workspace.
- **HeyGen:** Free plan; 1 regular video, 1 Video Agent video and 1 digital-twin allowance remaining (reset 2026-12-31 UTC). Existing rights evidence in this project says Free outputs are non-commercial; no pilot generation was started. Do not use for monetized pilot output unless current terms are independently verified to permit commercial use.
- **Cloud assembly:** Higgsfield Editing Room completed a single-clip MP4 timeline render with no paid credits. Multi-shot episode assembly, narration, captions and localization remain unverified.
- **Conclusion:** no complete commercially usable USD 0 MCP generation path is verified at this check.

## New candidate: Coverr remote MCP — investigated 2026-12-28
Official pages:
- MCP overview and account/credit FAQ: https://coverr.co/mcp
- Current license (dated Dec 14, 2026): https://coverr.co/license
- Developers/API overview: https://coverr.co/developers

What the provider currently states:
- Remote MCP endpoint: `https://mcp.coverr.co/mcp`; no local server process is required by the provider's instructions.
- Free API key: 50 calls/hour; official MCP FAQ states the Free account includes 1,000 AI-generation credits/month.
- The MCP exposes stock video/music search, AI video/image/audio generation, asynchronous wait operations, and account/credit checks.
- Coverr's license says user-created AI generations are owned by the user as between the user and Coverr and may be sold or used commercially. The license explicitly says model-provider terms also apply and puts output/IP review responsibility on the user.
- Free API posts made with API content require one "Videos by Coverr (coverr.co)" credit in the post description/caption. Free stock content and AI-library content are licensed differently from a user's own generated outputs; do not confuse them.
- The license prohibits using Coverr material to train AI models and warns against likeness, trademark, and third-party IP risks.

Status for this project: **PROMISING — NOT YET ACCOUNT-VERIFIED OR APPROVED FOR GENERATION.**
- The user has not connected Coverr in this ChatGPT workspace. No account balance, exact model availability, per-shot credit cost, watermark/export settings, or model-specific rights have been checked.
- The stated 1,000 credits/month does not establish how many seconds or clips can be generated; the actual model price must be queried from the connected account.
- Next safe step: owner connects Coverr MCP with their own account/API key using the provider's official setup flow. Then perform read-only account, model, price, license and export checks. Do not call generation until the exact job is confirmed to cost zero and model terms permit commercial use, or obtain separate explicit approval for any charge.
- Candidate is not yet a complete production path: narration, music/SFX, multi-shot cloud assembly, subtitles/localization and final export must still be validated. Existing Higgsfield cloud MP4 renderer remains proven only for a single short clip.
- Official pricing reference for comparison: Hugging Face Inference Providers currently lists no included monthly credits for Free users, so it is not a qualifying fallback: https://huggingface.co/docs/inference-providers/pricing.


## Coverr MCP access correction — 2026-12-28
The previous Coverr candidate notes need two important qualifications:

1. **ChatGPT connection eligibility:** OpenAI's current custom-MCP help article says custom MCP server connections are available to ChatGPT Business and Enterprise/Edu workspaces on web. The current ChatGPT account for this project is Free, so a custom Coverr connector cannot presently be assumed available in this workspace. Do not recommend upgrading or paying; the project budget remains USD 0. If an already-available eligible workspace is supplied by the owner, use its secure connector UI. Otherwise pause and ask for direction. Source: https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt

2. **Free-generation ambiguity:** Coverr's marketing MCP FAQ states 1,000 AI-generation credits/month on Free, but the technical MCP docs explicitly say generation requires an active subscription with available credits and is not part of the free API tier. The technical docs describe `get_account_status` as returning tier, subscription status, free/plan/extra/total credit breakdown and parallel limits. This conflict must be resolved from a read-only account-status response; do not infer that the free API key includes free generation and do not call a generation endpoint to test it. Sources: https://coverr.co/mcp and https://api.coverr.co/docs/mcp

The technical docs specify that `list_ai_models` exposes active models, `key`, supported config/input fields, modes, `pricePerUnit`, generation time, and video duration/aspect-ratio/resolution support. Video pricing is per second. `list_generations` is read-only and costs no credits. Generation tools spend credits and require separate explicit owner approval after the USD 0 and commercial-rights gates pass.

Security: never place provider API keys in repository files, prompts, issues, or chat. A Coverr key was disclosed in chat during this session; the owner must revoke it and create a replacement before future use. Replacement credentials must be entered only through secure connector authentication UI. No key value is recorded here.
