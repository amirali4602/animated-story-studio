# Text-Only Shot Package Validation Workflow

This checklist validates planning documents only. It does not validate generated media, provider feasibility, commercial rights or safety of a real-world production.

## Deterministic checks

For every shot:
1. A unique shot ID and target duration range are present.
2. Start and end states name character/prop IDs, positions, support/contact, environment landmarks, light/weather and screen direction where relevant.
3. Action phases start at 0%, end at 100%, are ordered, contiguous and non-overlapping; each phase has positive duration and total coverage is exactly 100%.
4. The end state matches the next shot's start state, or the document explicitly records a motivated time/location discontinuity and preserved identity traits.
5. Every referenced character, prop and environment ID resolves to a versioned design bible or is explicitly marked PROVISIONAL.
6. Every provider-dependent camera/motion/technical feature is UNKNOWN until a connected provider's exact tool schema confirms it.
7. Acceptance criteria are observable pass/fail statements, not subjective claims alone.
8. All unresolved references, rights, costs, settings and owner decisions are explicitly BLOCKED/UNKNOWN.
9. Infant-related shots preserve continuous head/body support, clear airway, secure non-compressive wrap and sheltered support surface; no falling, dangling, exposed cold infant or unsafe talon contact.
10. Subtitle-safe space is reserved without obscuring faces or critical action.

## Episode 001 test cases

| Case | Expected result |
|---|---|
| V-01 | Eight unique IDs SH-001 through SH-008; no missing or duplicate shot. |
| V-02 | Each action phase sequence is contiguous, begins at 0 and ends at 100. |
| V-03 | SH-001 end infant/wrap/palace axis is inherited by SH-002 start. |
| V-04 | SH-002 end supported-lift preparation transitions to SH-003 start with both hands/forearms supporting infant against torso. |
| V-05 | SH-003 end at ledge transitions to SH-004 start at same ledge, weather and carry orientation. |
| V-06 | SH-004 end infant-on-padded-surface and father exit transitions to SH-005 start without infant or weather reset. |
| V-07 | SH-005 end Simurgh beside infant transitions to SH-006 start with same stance, scale and wing position. |
| V-08 | SH-006 end supported airborne carry transitions through the SH-007 ledge-to-nest flight; ENV-ALBORZ remains the opening geography, ENV-NEST is revealed continuously, ZAL-NB and PROP-WRAP persist through safe nest placement, then age/time transition to ZAL-CH occurs without an unexplained teleport. |
| V-09 | SH-007 declares a deliberate age/time discontinuity; SH-008 inherits the child and Simurgh identity plus nest landmarks. |
| V-10 | Every character/prop/environment ID resolves to a bible; no unversioned invented visual details. |
| V-11 | Infant safety checks pass for SH-001–SH-006, including visible support and unobstructed face/airway. |
| V-12 | Every shot has at least one observable acceptance criterion and a non-empty unresolved-input list while status remains BLOCKED. |
| V-13 | Provider-specific camera controls, output settings, costs, rights and export assumptions remain UNKNOWN absent evidence. |
| V-14 | All shots and the batch manifest remain BLOCKED until the complete zero-cost/commercial/export/assembly gate and separate owner approval pass. |

## Review record — 2027-01-01

**Result:** V-01 through V-14 PASS for the current text-only planning documents. This is a document review, not generated-media QA.

- V-01: Confirmed exactly eight unique headings, SH-001 through SH-008.
- V-02: Checked every action phase sequence: all eight start at 0%, end at 100%, are ordered, contiguous, non-overlapping and positive-duration. Phase splits were also checked by a small text parser; this does not validate motion.
- V-03–V-09: Manually compared each adjacent shot's end/start state. Palace/infant state, supported father carry, ledge approach, infant placement/weather, Simurgh stance/wing position, continuous flight from ENV-ALBORZ to ENV-NEST, wrap retention through nest placement and explicit growth/time discontinuity are represented.
- V-10: Reconciled all entity IDs used in the shot packages against the canonical continuity ledger and the five design/prop bibles. Newborn/child states are variants under CHAR-ZAL v1.0; environment variants resolve under ENV-EP001 v1.0. A follow-up audit explicitly includes ZAL-NB, PROP-WRAP and ENV-ALBORZ during the opening/placement phases of SH-007.
- V-11: Cross-checked SH-001–SH-006 against the wrap bible and added explicit shared constraints to the shot packages: unobstructed face/nose/mouth, non-compressive wrap, continuous head/body support and stable sheltered support.
- V-12: Each shot has observable pass criteria and explicit blocked inputs.
- V-13–V-14: Provider controls/settings remain UNKNOWN; every shot and the batch manifest remain BLOCKED with no owner execution approval.

The review does not approve the proposed character/environment designs, prove provider support, certify infant safety in generated media, measure narration, or validate subtitles in a player. Any source change requires rerunning all cases.

## Failure handling
A failed planning check blocks the affected shot and dependent handoffs. Correct the source package, update the continuity ledger and batch manifest, then rerun the entire episode checklist. Do not silently downgrade a failed criterion or claim media-level QA from text-only checks.

- Follow-up SH-007 continuity audit: the first two phases still contain newborn Zal and PROP-WRAP; ENV-ALBORZ is the opening flight geography before ENV-NEST is reached. Updated the shot package, continuity ledger and batch manifest together. Rechecked the V-08 handoff requirement; no media-level continuity claim is made.
