> **Architecture decision added 2026-12-28:** The owner requires all animation/video generation to be performed by cloud AI tools connected to ChatGPT through MCP, not by local software. This supersedes the local-toolchain-first pilot recommendation in the historical research below. The current architecture, live provider capability snapshot and generation controls are documented in [AI_GENERATION_ARCHITECTURE.md](AI_GENERATION_ARCHITECTURE.md). Local editor hardware checks are no longer a Sprint 1 gate; cloud assembly capability and commercially usable MCP generation access are the relevant gates. The remaining story/platform/audience acceptance gates still apply.

# Sprint 1 Research — Creative System and Zero-Budget Pilot

**Research snapshot:** 2026-12-28 (evidence update; initial account snapshot remains 2026-12-27)  
**Repository baseline:** `0265633b534dcfd972c39109cbdfa56392ace2b8`  
**Status:** Research pass completed; Sprint 1 acceptance remains OPEN pending a local editor/hardware fit check and source-text verification before production.

## 1. Executive decisions

- Do not depend on paid AI video generation for the pilot. The live connected Runway workspace reports zero credits; Higgsfield is free-tier with limited credits and watermark risk; HeyGen's free output is personal/non-commercial under current terms.
- The most robust zero-budget base stack is **Blender + OpenToonz or Blender Grease Pencil + Kdenlive/Shotcut**. Blender covers 3D and 2D Grease Pencil; OpenToonz is a dedicated 2D pipeline; Kdenlive and Shotcut are free/open-source editors.
- Roblox Studio is a free, dedicated 3D route for Roblox-style stories, with built-in rig and keyframe animation. Use only assets with documented rights and do not assume game footage, avatar assets, music or popular IP are cleared for external monetized videos.
- Pilot story candidate ranked first: **Zal and the Simurgh** (from the Shahnameh), adapted in original prose after checking the Persian source and the 1900 James Atkinson translation. It has a striking visual hook, clear emotional arc and strong localization potential. The online transcription is marked as needing proofreading, so it is a candidate, not yet script-approved.
- Recommended first pilot: a 60–90 second vertical, original-prose, 2.5D/storybook adaptation with a language-neutral beat sheet and separate English, Persian and German narration/subtitle masters. No AI-generated output is required.

## 2. Live connected-account checks

Checked through the connected application accounts on 2026-12-27. These are account/workspace readings, not public pricing claims.

| Service | Connected account result | Practical consequence |
|---|---|---|
| Higgsfield | Profile connection succeeded. Free plan; 10 credits. One free generation remained in each of two counters: AI-influencer/motion-control/object-replacement group (up to 30 seconds; 480p/720p parameters) and Cameo (up to 30 seconds). | Those counters are specific feature groups, not a general free text-to-video allowance. Do not assume they can make story shots. |
| Higgsfield trial | Eligible for an `mcp_limited` trial, but no trial is active and unlimited generations are unavailable. | Do not start a trial without the owner's explicit approval. |
| Runway | Connected workspace is on Free; current connector reports 0 total, 0 plan and 0 purchased credits. | No current generation can be budgeted from this workspace. |
| HeyGen | Connected account is Free. Account tool reports 1 remaining video, 1 Video Agent video and 1 digital-twin allowance; reset timestamp 2026-12-31T23:59:59Z. | Account quota is not a commercial license. Do not use free outputs in a monetized pilot. |

### Official terms and plan evidence

**Higgsfield**
- Its current Free-plan help page says there is no monthly credit allowance; free-plan generations consume credits or available free-generation counters, one generation at a time; a visible watermark can appear; free plan model availability is limited. https://higgsfield.ai/creator-hub/help-center/plans/what-does-the-free-plan-include
- Terms section 4.4 says Higgsfield does not claim ownership of inputs/outputs and does not restrict commercial use of outputs. The same terms permit use of content to train/improve models; generated outputs are not exclusive, and output use to train another AI model is restricted. https://higgsfield.ai/terms-of-use-agreement
- Decision: commercial permission is promising, but watermark and model-training/privacy tradeoffs make it unsuitable as a core dependency. Avoid uploading confidential, unpublished material unless comfortable with the terms. The 10-credit account balance must not be interpreted as 10 free video generations.

**Runway**
- Official Free-plan help says the plan normally includes 125 one-time credits, no renewal/refresh after spending, 5GB storage, changing model availability and a watermark on every free-plan generated video. It also says credits cannot be purchased on Free. https://help.runwayml.com/hc/en-us/articles/50404627334547-Free-plan-details
- The connected workspace currently reports zero credits, so the public plan's stated 125-credit allocation is not available in this account snapshot. Treat the live workspace balance as controlling.
- Runway says users retain ownership and can use generations commercially, including YouTube monetization and Instagram Reels, without mandatory Runway credit. https://help.runwayml.com/hc/en-us/articles/18927776141715-Usage-rights
- Decision: not usable for generation now; if future credits become available, free watermark and model availability still need review before use.

**HeyGen**
- Connected account is Free, with the per-feature allowances above.
- Current official Help Center says Free users receive 1–3 videos depending on region, up to 1 minute and 720p, and free videos are for personal, non-commercial use. https://help.heygen.com/en/articles/15125761-heygen-credit-based-pricing-plans-subscriptions-explained
- Current Terms say the user owns free-plan input, but HeyGen retains ownership of Free Plan output and grants only a limited, revocable license for personal, non-commercial and internal evaluation; monetization, advertising and revenue-generating use are excluded. https://www.heygen.com/terms
- Decision: exclude from any monetized pilot. It may be used for private experimentation only if the user accepts the terms and a suitable asset is not being uploaded without consent.

## 3. Editing and animation software

### DaVinci Resolve Free
Blackmagic's official page says the free version supports virtually all 8-bit video formats up to 60fps and Ultra HD 3840x2160; Studio adds additional AI/FX features and 10-bit up to 120fps / beyond 4K. https://www.blackmagicdesign.com/products/davinciresolve
- Good candidate for final picture, color and Fairlight audio if the user's hardware supports it.
- Exact current minimum hardware requirements were not independently established in this research pass. Do not promise performance until the user's machine specs and the installer requirements are checked.

### Zero-cost alternatives
- **Kdenlive:** GPL free software with no license fees, subscriptions or premium unlocks; cross-platform Windows/macOS/Linux/BSD; includes editing, titles and subtitle workflow. https://kdenlive.org/about/ and https://kdenlive.org/
- **Shotcut:** free/open-source, Windows/macOS/Linux, broad codec support and up to 4K; FAQ explicitly permits commercial use of the software under GPLv3. https://www.shotcut.org/ and https://www.shotcut.org/FAQ/
- **Blender:** free software usable for any purpose, including commercially; GPL governs Blender software distribution, not ownership of a user's rendered film. Check licenses of add-ons/assets separately. https://www.blender.org/about/license/
- **OpenToonz:** dedicated 2D animation software, free for commercial and non-commercial projects under its published rules. https://opentoonz.github.io/e/
- **Krita:** frame-by-frame raster animation with timeline, onion skin, audio support and export; suitable for hand-drawn short sequences, not a full nonlinear editor. https://docs.krita.org/en/user_manual/animation.html

### Recommendation
Use **Kdenlive** as the default editor on an unknown/limited PC; keep DaVinci Resolve as an optional higher-capability editor after hardware verification. Use Shotcut as a simpler fallback. Do not install multiple editors until one is selected and tested.

## 4. Practical 2D and 3D pipelines by style

| Style | Practical zero-budget route | 2D/3D | Notes and constraints |
|---|---|---|---|
| Anime-inspired | OpenToonz or Krita for hand-drawn/key poses; Blender Grease Pencil for hybrid multiplane shots; Kdenlive for edit | Primarily 2D, optional 2.5D | Use an original visual language, not a living artist's exact signature style or protected character designs. Anime is a broad medium/style descriptor, not a rights grant. |
| Roblox storytelling | Roblox Studio rigs + Animation Editor/Graph Editor; build original sets/props; capture planned camera shots; Kdenlive/Shotcut edit | 3D | Roblox Studio is free on Windows/Mac. Built-in editor creates keyframe animations on rigs. Verify each toolbox/Marketplace asset and IP license; avoid unlicensed branded characters, music and experiences. |
| Stickman | OpenToonz vector/peg or cut-out rig; Blender Grease Pencil; simple reusable limb rigs | 2D or 2.5D | Lowest asset burden and easiest style for frequent short episodes; strong candidate for first production test if drawing capacity is limited. |
| Cartoon | OpenToonz/Krita for hand-drawn; Blender Grease Pencil for cut-out; Blender for toon-shaded 3D | 2D/3D | Use a small reusable cast, expression sheet and limited animation; prioritize readable silhouettes. |
| Cinematic | Blender modeling, rigging, lighting, camera and render; Kdenlive/Resolve post | 3D | Highest asset/render workload. Reuse sets and rigs; begin with low-resolution animatics and short shots. |
| Clay / stop-motion | Physical clay + phone camera + fixed tripod/light; capture frame sequence, assemble in Kdenlive/Shotcut. Alternative: Blender materials/lighting for clay-like 3D | Physical stop-motion or 3D | Physical route needs no paid software but needs stable lighting, camera and manual frame capture. Do not assume a mobile stop-motion app's free tier or watermark policy without separate verification. |

Evidence:
- Blender Grease Pencil supports traditional 2D, cut-out animation, motion graphics and storyboarding within Blender's 3D environment. https://docs.blender.org/manual/en/latest/grease_pencil/introduction.html
- OpenToonz states it is free for commercial and non-commercial 2D animation. https://opentoonz.github.io/e/
- Krita supports frame-by-frame animation, timeline and onion skin. https://docs.krita.org/en/user_manual/animation.html
- Roblox Studio is a free Windows/Mac app; its Animation Editor and Graph Editor support rig animation, keyframes and animation logic. https://create.roblox.com/docs/studio/setup and https://create.roblox.com/docs/animation/editor
- Roblox says use of another party's IP without permission can result in removal/account action; credit or non-monetization does not itself cure infringement. https://create.roblox.com/docs/production/publishing/ip-guidelines

## 5. YouTube and Instagram publishing policy snapshot

Policies checked 2026-12-27. Recheck before each publishing batch because platform rules, monetization availability and regional eligibility change.

### YouTube
- **Synthetic/altered media:** disclosure is required when content meaningfully alters or generates realistic people, events or places. Clearly fantastical or stylized animation is generally outside the examples that require disclosure, but realistic synthetic scenes, real-person impersonation or altered real footage must be disclosed. YouTube may add labels; repeated failure to disclose can trigger penalties. https://support.google.com/youtube/answer/14328491
- **Shorts:** square or vertical uploads up to 3 minutes are categorized as Shorts under the current standard-channel rule for uploads since 2024-10-15. https://support.google.com/youtube/answer/15424877
- **Made for Kids:** decide per content's intended audience using subject matter, child-directed characters/themes/games/stories and other factors. Animation alone does not automatically make content child-directed. Made-for-kids videos lose features including comments, notifications and personalized advertising. https://support.google.com/youtube/answer/9632097 and https://support.google.com/youtube/answer/9527654
- **Kids/family quality:** confusing storylines, mass-produced/autogenerated feel, misleading/sensational presentation or inappropriate use of children's characters can harm monetization and recommendations. https://support.google.com/youtube/answer/10774223
- **Monetization:** expanded YPP entry in eligible countries requires 500 subscribers, 3 public uploads in 90 days and either 3,000 qualified public watch hours in 12 months or 3 million qualified Shorts views in 90 days. Ad revenue sharing generally requires 1,000 subscribers plus either 4,000 qualified public watch hours in 12 months or 10 million qualified public Shorts views in 90 days. Country eligibility and channel review also apply. https://support.google.com/youtube/answer/13429240 and https://support.google.com/youtube/answer/72851
- **Originality:** reused or mass-produced/repetitive content without meaningful original creative contribution can be ineligible. A template-based pipeline must still produce genuinely distinct storytelling, editorial choices and value. https://support.google.com/youtube/answer/1311392

### Instagram
- Meta's 2026-12-02 update says realistic AI-generated content that requires a label but remains unlabeled can become ineligible for recommendations; where Meta detects it, reach may be limited. Creators should self-disclose AI-generated realistic content and use the platform's AI info tools when applicable. https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/
- Instagram Partner Monetization Policies warn that mass-produced, high-volume template content without meaningful individual creative/editorial contribution may be ineligible for monetization. https://srt.facebook.com/help/instagram/512371932629820
- Instagram monetization features and availability are account-, country- and product-dependent. Do not assume an eligible Reels view automatically earns money; check the account's Professional Dashboard and current policy before planning revenue.
- Keep story originality, asset provenance, accurate captions and non-deceptive metadata as release requirements.

## 6. Story source and translation rights audit

The current story catalogue is a list of research leads, not a rights clearance. The underlying medieval works are old, but the exact translation, edition, annotations, transcription, illustrations, recordings and modern adaptations may have separate rights.

### Strongest candidate source located
- Wikisource's *Persian Literature, Volume 1* identifies the volume as published in 1900 and lists James Atkinson among the translators. The index is marked "To be proofread" / not fully validated. https://en.wikisource.org/wiki/Index:Persian_Literature_(1900),_vol._1.djvu
- The chapter "Zál, the Son of Sám" contains the childhood and Simurgh rescue narrative. https://en.wikisource.org/wiki/Persian_Literature/Volume_1/The_Sh%C3%A1h_N%C3%A1meh/Z%C3%A1l,_the_Son_of_S%C3%A1m
- This is a useful historical translation source; its online transcription needs cross-checking against the page scan and an authoritative Persian text before script approval. Do not copy its phrasing into the script. Write an original retelling based on verified story events.
- Ferdowsi's underlying epic is medieval; Atkinson died in 1852. The 1900 English translation is a strong public-domain candidate in the US and EU term framework, but this is not a universal legal opinion. Do not reuse the scan's modern formatting or third-party site layout. Check territory-specific rights if monetizing internationally.

### Catalogue triage
| Candidate | Hook / visuals | Localization | Rights confidence at research stage | Recommendation |
|---|---:|---:|---:|---|
| Zal and the Simurgh | 5/5 | 5/5 | High for underlying epic and 1900 Atkinson translation; source transcription still needs checking | **Pilot #1** |
| Kaveh and Zahhak | 5/5 | 4/5 | High for same 1900 source family; exact chapter/source needs review | #2; strong dramatic arc, assess violence/audience |
| Rostam's first labours | 5/5 | 4/5 | High for underlying epic; exact episode/translation needs review | #3; episodic franchise, more action and asset work |
| Zal and Rudabeh | 4/5 | 4/5 | High for old source family; exact source and romance adaptation need review | #4; longer relationship arc |
| Sohrab and Rostam | 5/5 | 4/5 | High for old epic; exact source needs review | #5; powerful but tragic/heavy |
| Fisherman and the Genie | 5/5 | 5/5 | Medium/low until exact collection version and translation are identified | Hold pending source audit |
| Merchant and the Genie | 4/5 | 5/5 | Medium/low until exact version/translation is identified | Hold pending source audit |
| Sinbad voyages | 5/5 | 5/5 | Medium/low; multiple textual traditions and translations | Hold pending provenance |
| Rumi parables | 4/5 | 5/5 | Low until exact poem/translation is identified | Hold; do not use modern translation by default |
| Hafez ghazal-inspired stories | 3/5 | 4/5 | Low/medium; exact poem/translation and adaptation rights need review | Better for later poetic shorts |
| Saadi anecdotes | 4/5 | 5/5 | Medium; exact Golestan/Bustan edition and translation need review | Good later short-form candidate |
| Conference of the Birds | 4/5 | 4/5 | Medium; exact Attar text/translation need review | Later multi-episode arc |
| Nezami romances | 4/5 | 4/5 | Medium; exact source/translation and age suitability need review | Later long-form arc |

Scores are editorial assessments, not audience data or legal determinations.

### Rights process before scripting/publishing
For every selected story, record the original work, author, exact edition, translator/adapter, publication date, territory, source URL, evidence, and intended use. Verify the source text; write new prose; avoid copying translation language, modern illustrations, audiobook readings, music or protected character depictions. Unclear = UNVERIFIED; do not publish or monetize.

## 7. Multilingual episode and continuity system

### Episode deliverables
- One canonical, language-neutral story beat sheet.
- Three separately reviewed scripts: English, Persian and German. Do not combine three languages in a single voice track.
- Three narration tracks and subtitle files (SRT/VTT), plus localized title, description, thumbnail text and pronunciation guide.
- Shared visual edit where timing permits; adjust line timing and subtitle breaks per language rather than forcing literal translation.
- Master 9:16 vertical edit (recommended 60–90 seconds for the pilot); export platform-specific versions. YouTube Shorts currently permits up to 3 minutes for square/vertical videos; shorter first pilot is easier to finish and test.
- Optional 16:9 horizontal extended version only after the vertical pilot is accepted.

### Continuity bible
Assign stable IDs to story, episode, character, environment, prop, costume, shot and audio assets. Keep:
- Character model sheets (front/side/three-quarter, height/proportions, silhouette, palette, facial expressions, costume and age).
- Environment sheets (layout, scale, landmarks, lighting/time of day, palette).
- Prop and costume inventories; track possession, damage and changes by scene.
- Shot list and storyboard with shot IDs, screen direction, camera distance/movement, focal length or 2D equivalent, frame rate and duration.
- Timeline of events, character knowledge/emotional state, relationships and pronunciation of names.
- Asset provenance: creator/source/license, generation tool/model/version, prompt, seed if supplied, date and edit history.
- Localized glossary, name transliterations, pronunciation and approved equivalents.

### Localization workflow
1. Freeze story facts and beat order in the canonical beat sheet.
2. Draft the master script; preserve meaning, not sentence structure.
3. Create EN/FA/DE adaptations with native-language review; adapt idioms, humor, names and cultural references.
4. Record narration separately per language; check pronunciation, pace and emotional intent.
5. Create language-specific subtitles and verify Persian right-to-left rendering, punctuation and mixed-script names.
6. QC that no localized line changes story facts, character motivation or continuity.

## 8. Recommended zero-budget pilot workflow

1. **Rights gate:** verify the Persian Zal episode and 1900 Atkinson source against the scan; write a rights record. No generation/publication until this passes.
2. **Story gate:** prepare a 60–90 second beat sheet, audience decision and age-suitability review.
3. **Visual direction:** first test a 2.5D storybook/cut-out look in Blender Grease Pencil or OpenToonz. Keep the Simurgh as an original design, not copied from a modern illustration.
4. **Animatic:** create 6–10 storyboard panels and a timed voice scratch track; use simple shapes/placeholders.
5. **Assets:** draw/build a small reusable set: mountain nest, Sam's camp, Zal, Simurgh, swaddling cloth and a few atmospheric props.
6. **Animation:** limited animation (camera moves, parallax, held poses, wing movement and expressive close-ups) to keep labor bounded.
7. **Voice:** record original narration locally in EN/FA/DE; do not use HeyGen Free for commercial output. Do not clone a real voice without permission.
8. **Edit:** Kdenlive default; DaVinci Resolve only after hardware fit is checked. Use original or individually rights-cleared music/SFX, or no music.
9. **QC:** review script, translations, subtitles/RTL, synchronization, continuity, provenance, AI disclosures and audience classification.
10. **Exports:** 9:16, 1080x1920 target where source/project permits; keep a clean master, subtitle files and editable project. No watermark-removal tricks.
11. **Publish only after owner review** and verify platform/account/country eligibility.

## 9. Remaining research gaps / Sprint 1 gate

- [ ] Verify DaVinci Resolve current minimum hardware requirements and compare against the user's actual PC specifications.
- [ ] Cross-check the 1900 Atkinson chapter against the scanned source and a reliable Persian text; create a completed rights record.
- [ ] Verify country-specific YouTube YPP availability and the owner's monetization/account eligibility; platform thresholds alone do not guarantee access.
- [ ] Confirm Instagram professional account and country/product monetization eligibility in the account's Professional Dashboard.
- [ ] Decide whether the pilot's intended audience is general audience or child-directed before final script/metadata.
- [ ] Owner approval of the pilot story and visual direction before production begins.

## Sources — official / primary
- Higgsfield Free plan: https://higgsfield.ai/creator-hub/help-center/plans/what-does-the-free-plan-include
- Higgsfield Terms: https://higgsfield.ai/terms-of-use-agreement
- Runway Free plan: https://help.runwayml.com/hc/en-us/articles/50404627334547-Free-plan-details
- Runway Usage rights: https://help.runwayml.com/hc/en-us/articles/18927776141715-Usage-rights
- HeyGen Free plan: https://help.heygen.com/en/articles/15125761-heygen-credit-based-pricing-plans-subscriptions-explained
- HeyGen Terms: https://www.heygen.com/terms
- Blackmagic DaVinci Resolve: https://www.blackmagicdesign.com/products/davinciresolve
- Blender license: https://www.blender.org/about/license/
- Blender Grease Pencil: https://docs.blender.org/manual/en/latest/grease_pencil/introduction.html
- OpenToonz: https://opentoonz.github.io/e/
- Krita animation: https://docs.krita.org/en/user_manual/animation.html
- Kdenlive: https://kdenlive.org/about/
- Shotcut: https://www.shotcut.org/FAQ/
- Roblox Studio: https://create.roblox.com/docs/studio/setup
- Roblox animation: https://create.roblox.com/docs/animation/editor
- Roblox IP guidelines: https://create.roblox.com/docs/production/publishing/ip-guidelines
- YouTube AI disclosure: https://support.google.com/youtube/answer/14328491
- YouTube Shorts: https://support.google.com/youtube/answer/15424877
- YouTube Made for Kids: https://support.google.com/youtube/answer/9632097
- YouTube kids/family quality: https://support.google.com/youtube/answer/10774223
- YouTube YPP: https://support.google.com/youtube/answer/13429240
- YouTube monetization policy: https://support.google.com/youtube/answer/1311392
- Meta AI labels (2026 update): https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/
- Instagram monetization policy: https://srt.facebook.com/help/instagram/512371932629820
- Wikisource 1900 edition index: https://en.wikisource.org/wiki/Index:Persian_Literature_(1900),_vol._1.djvu
- Wikisource Atkinson Zal chapter: https://en.wikisource.org/wiki/Persian_Literature/Volume_1/The_Sh%C3%A1h_N%C3%A1meh/Z%C3%A1l,_the_Son_of_S%C3%A1m


## 10. Sprint 1 evidence update — 2026-12-28

### 10.1 Corrected Atkinson edition identification and source cross-check

The earlier research note described the Atkinson source as a 1900 edition. That description was imprecise and is corrected here.

- The digitized scan used for direct comparison is *The Sháh Námeh of the Persian Poet Firdausi*, translated and abridged by James Atkinson and edited by Rev. J. A. Atkinson. Wikimedia Commons/Internet Archive catalogue metadata identifies this particular scan as a Routledge publication dated **1892**; its title page names both translator and editor. The relevant chapter is headed “Zál, the Son of Sám” and begins on printed page 49 of the scan.
- Encyclopaedia Iranica's bibliography distinguishes Atkinson's 1832 translation from the revised edition edited by James Augustus Atkinson in 1886 and a 1898 reprint. Do not call the checked scan a 1900 edition. The catalogue metadata and bibliographic record should be cited separately rather than conflated.
- A separate Qatar National Library record identifies the 1832 edition as translated and abridged by James Atkinson and edited by J. A. Atkinson, with a “No Known Copyright” rights statement. This supports historical provenance but is not a substitute for jurisdiction-specific legal advice.
- Cross-check completed against the Persian text of Ferdowsi's *Shahnameh*, “Manuchehr, section 2 — story of Zal, the white-haired newborn son of Sam” on Ganjoor. The Persian passage records the white-haired birth, Sam's rejection and abandonment of the infant, the Simurgh finding and raising him, Sam's remorseful dream, and the Simurgh returning Zal to his father with a feather as a future aid. The Atkinson scan covers the same core sequence, though it is an abridged English rendering and differs in details/wording.
- Encyclopaedia Iranica's scholarly entry on Simorgh independently describes the bird as Zal's savior, tutor and guardian in Ferdowsi's Shahnameh. The Fitzwilliam Museum's manuscript entry independently summarizes the infant rescue and return-to-Sam episode.
- Rights decision: the underlying medieval story is an appropriate candidate for an original adaptation. The 1892 scan is catalogued as public domain in the United States; the 1832 edition has a “No Known Copyright” statement in the Qatar National Library catalogue. This does **not** create a universal rights guarantee for every territory or every edition/editorial contribution. Write fresh prose from verified story events; do not copy Atkinson's wording, Ganjoor's modern commentary/translation, modern illustrations, scans' layout, or recordings. Create original Simurgh artwork and retain source attribution in the production record.

Evidence checked 2026-12-28:
- 1892 scan and metadata: https://commons.wikimedia.org/wiki/File:The_Shah_Nameh_of_the_Persian_poet_Firdausi_(IA_shahnamehofpersi00firdiala).pdf
- Direct scan, “Zál, the Son of Sám”, printed pp. 49–52: https://upload.wikimedia.org/wikipedia/commons/8/84/The_Shah_Nameh_of_the_Persian_poet_Firdausi_%28IA_shahnamehofpersi00firdiala%29.pdf#page=85
- Bibliography of English Shahnameh translations: https://www.iranicaonline.org/articles/sah-nama-translations-iii-english/
- Persian source, Ganjoor, Manuchehr section 2: https://ganjoor.net/ferdousi/shahname/manoochehr/sh2
- Scholarly Simorgh entry: https://www.iranicaonline.org/articles/simorg/
- Fitzwilliam Museum manuscript context: https://shahnameh.fitzmuseum.cam.ac.uk/explore/objects/no-45-the-simorgh-restores-zal-to-sam
- Qatar National Library 1832 edition record: https://ediscovery.qnl.qa/islandora/object/QNL:00021856

### 10.2 DaVinci Resolve hardware gate

- The current Blackmagic Design support catalogue identifies DaVinci Resolve 21 / 21.1 releases in 2026. The current download page states minimum OS versions, including Windows 10 Creators Update, but the public page inspected did not provide a complete current RAM/CPU/GPU/VRAM specification.
- The project therefore must not repeat the older Resolve 20 feature/hardware assumptions as a confirmed Resolve 21 compatibility decision.
- Hardware fit remains **UNVERIFIED** until the owner provides OS version, CPU, installed RAM, GPU model and dedicated/shared VRAM, and available free storage. Kdenlive remains the default zero-budget editor until then.
- Evidence: https://www.blackmagicdesign.com/uk/support and https://www.blackmagicdesign.com/tw/event/davinciresolvedownload

### 10.3 Publishing eligibility and audience gate

- YouTube's current expanded YPP documentation lists Germany among supported countries/regions; the full YPP availability page is broader. This is only a country-level program availability check, not proof that this user's channel is based in Germany or eligible to monetize. Channel country and AdSense/payment eligibility must be confirmed from the owner's actual account.
- Instagram Partner Monetization Policies state that creators must reside in an eligible country where the specific monetization product is available, maintain an established presence and comply with payment/content rules. High-volume repetitive template content without meaningful individual creative/editorial contribution may be ineligible. Country and product eligibility still require the account's Professional Dashboard.
- Do not infer the publishing account country from device location, estimated location, residence history or language. Ask the owner for the country actually configured on the YouTube channel and the country/residence associated with the Instagram professional account.
- Audience classification remains undecided. The owner must state whether the pilot is intended for a general audience or specifically directed to children; the creative brief and upload metadata must follow that decision.
- Evidence: https://support.google.com/youtube/answer/13429240, https://support.google.com/youtube/answer/7101720, https://srt.facebook.com/help/instagram/512371932629820

### 10.4 GitHub validation

A lightweight GitHub Actions documentation-integrity workflow is included in PR #2. It checks required project documents and the mandatory next-session prompt using Python's standard library. GitHub has returned no workflow run or status for the current PR head; do not report tests as passing until a run is available and tied to the exact commit.
