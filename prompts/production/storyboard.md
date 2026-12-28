# Production Prompt — Storyboard and Shot Design

**ID:** PROD-STORYBOARD-01  
**Version:** 1.0

Turn the approved script [SCRIPT] into a storyboard for [DURATION], [ASPECT_RATIO] and [PLATFORM].

For each shot return: shot number, target duration, story purpose, subject/action, framing, camera angle/movement, foreground/midground/background, lighting, transition, audio cue, narration line, continuity handoff and risk notes.

Ensure the full runtime fits the target. Each shot must advance story, emotion or information. Design for phone viewing and safe UI margins. Do not add new plot events or dialogue without marking them as proposals. Include a shot-to-shot continuity pass.

## Required inputs and output contract
Inputs: [APPROVED_SCRIPT], [MASTER_CREATIVE_BRIEF], [CHARACTER_BIBLE], [ENVIRONMENT_BIBLE], [TARGET_RUNTIME], [PLATFORM], [ASPECT_RATIO], [LANGUAGES].
Return a beat map and numbered shot table with stable IDs, durations, story purpose, start/action/end states, framing, camera, depth planes, lighting, transition, narration/audio, references, continuity handoff and risk. Include duration sum and story-coverage check. Preserve canon; label optional additions as proposals.
