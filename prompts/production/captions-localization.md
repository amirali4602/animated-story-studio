# Production Prompt — Captions and Localization

**ID:** PROD-LOCAL-01  
**Version:** 1.0

Create subtitle and localization deliverables for [APPROVED SOURCE SCRIPT] in English, Persian and German.

Preserve plot, emotional intent, names and character relationships. Use natural target-language phrasing rather than word-for-word translation. Keep lines concise and readable at mobile size. Provide time-coded subtitle cues, speaker labels only when useful, pronunciation notes and a back-translation summary of any meaningful adaptation.

For Persian, enforce right-to-left text order, correct joining and punctuation, appropriate line breaks and font support. Check that mixed Latin names/numbers do not reorder the sentence. Do not burn captions into generated artwork; add them during editing.

## Required inputs and output contract
Inputs: [APPROVED_SOURCE_SCRIPT], [APPROVED_NARRATION_TIMECODES], [TARGET_RUNTIME], [PLATFORM], [AUDIENCE], [NAME_PRONUNCIATIONS], [EN_FA_DE_TARGETS].
Return separate narration scripts and subtitle files/segments for English, Persian and German. Each subtitle cue needs in/out time, text and optional speaker. Keep reading speed and line length suitable for mobile viewing; preserve meaning, not word order. Include adaptation notes, back-translation and unresolved terminology. Validate Persian Unicode, RTL order, joining, half-spaces, punctuation and mixed-script bidi behaviour in the final player/export.
