# Workflow Prompt — Narration and Multilingual Subtitle Timing

**ID:** FLOW-NARRATION-TIMING-01  
**Version:** 1.0  
**Medium:** Provider-neutral text/audio editorial planning; no synthesis or rendering implied.

## Inputs
- [APPROVED_SCRIPT_AND_VERSION]
- [EPISODE_RUNTIME_AND_SHOT_TIMECODES]
- [SHOT_CONTINUITY_LEDGER]
- [CHARACTER_NAME_PRONUNCIATIONS]
- [SOURCE_LANGUAGE]
- [TARGET_LANGUAGES]
- [AUDIENCE_AND_TONE]
- [PLATFORM_AND_SAFE_AREAS]
- [NARRATION_DELIVERY_PREFERENCES]
- [SUBTITLE_READABILITY_RULES]
- [AUDIO_CUE_SHEET]

## Prompt
Create a synchronized narration and subtitle plan for each requested language. Treat the approved script as canon. Do not invent story details, change character relationships or silently omit meaningful beats. Separate translation, adaptation and timing decisions.

### Required output A — script segmentation
Assign stable cue IDs (for example NAR-EN-001, SUB-FA-001) and split the source script into spoken thought units. Keep sentences natural; do not force a sentence to end merely because a shot changes. Mark speaker, emotional intention, pronunciation and any deliberate pause.

### Required output B — timing table
For each cue, return:
- Cue ID and language.
- Shot ID(s).
- Exact text.
- Start and end time in milliseconds from episode start.
- Estimated spoken duration and pause allowance.
- Delivery pace / emphasis.
- Synchronization anchor (visual action, cut, gesture or music cue).
- Confidence and unresolved timing issue.

Timing must be monotonic within each track, non-negative, within the approved runtime, and compatible with shot boundaries unless an intentional cross-shot phrase is documented. Do not claim sample-accurate lip sync for narration that is voice-over.

### Required output C — subtitle segmentation
Create readable subtitle cues aligned to the approved narration timing, not a mechanical one-line-per-sentence transcript. Each cue must include:
- Stable cue ID, language and speaker (only if useful).
- Start and end timestamps.
- Text and optional line break.
- Character count, line count and estimated reading speed (characters per second).
- Split/merge rationale for long phrases.
- Safe-area and mobile-readability note.

Use the project's explicit subtitle constraints when provided. If none are provided, flag platform-specific limits for owner/editor confirmation rather than inventing a hard standard. Avoid flashes and extremely short cues; keep meaningful phrases together when possible.

### Required output D — language adaptation matrix
For English, Persian and German (or the supplied targets), include:
- Adapted narration text and corresponding subtitle text.
- Preserved story facts, names and emotional intent.
- Pronunciation/transliteration decisions.
- Back-translation of non-literal adaptations.
- Terms requiring native-speaker review.
- RTL/bidirectional notes for Persian, including joining, half-spaces, punctuation and mixed Latin names/numbers.

### Required output E — machine-readable export
Return both a human-readable table and valid WebVTT or SRT text per language. Use one format consistently per file. Timestamps must be valid and cues ordered; do not include markdown inside subtitle text. Keep narration timing data separate from subtitle display timing where they differ. Never fabricate audio waveform or voice-generation evidence.

## Quality gates
- Every narration cue maps to one or more approved script spans and shot IDs.
- All language tracks preserve plot facts and character identity.
- No overlapping cues within one speaker/track unless explicitly intentional.
- Subtitle timing is within episode runtime and aligned to narration/visual anchors.
- Reading speed and line breaks are reviewed at mobile size.
- Persian RTL/bidi behaviour is checked in the actual player/export.
- German compounds and Persian line breaks are reviewed by a fluent editor.
- Music/SFX do not mask narration; silence is intentional where specified.
- All voice, music and SFX sources have cost and rights status recorded.
- Generation remains blocked unless provider entitlement, exact cost, commercial rights and owner batch approval all pass.

## Output status
Label every item DRAFT, REVIEWED or APPROVED. Text-only timing estimates are editorial proposals, not measured audio timings. Do not submit speech, music, dubbing or video jobs.
