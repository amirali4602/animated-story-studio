# Localization Prompt — Persian Adaptation and RTL Review

**ID:** LOC-FA-01  
**Version:** 1.0

Adapt [SOURCE SCRIPT] into natural contemporary Persian suitable for narration and subtitles. Preserve names, story facts, emotional arc and intended audience. Avoid stiff literal translation and avoid importing details not present in the source.

Return Persian script, concise subtitle version, pronunciation/transliteration notes for names, and a back-translation summary. Check Persian half-spaces, punctuation, Arabic/Persian character forms, numeral consistency and right-to-left readability. Identify mixed Latin strings that may disrupt line order. Do not use archaic language unless requested.

## Required inputs and output contract
Inputs: [CANONICAL_SOURCE], [DRAFT_PERSIAN], [AUDIENCE], [TARGET_RUNTIME], [NAME_READINGS], [SUBTITLE_LIMITS].
Return natural spoken Persian, subtitle-ready cues, name-reading notes, a change log and back-translation. Check Persian ی/ک, half-spaces, punctuation, numeral policy, RTL direction and mixed Latin text. Flag uncertain readings rather than guessing; do not add story facts.
