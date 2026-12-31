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
| V-08 | SH-006 end supported airborne carry transitions to SH-007 arrival at nest; the flight bridge is explicitly represented, not an unexplained teleport. |
| V-09 | SH-007 declares a deliberate age/time discontinuity; SH-008 inherits the child and Simurgh identity plus nest landmarks. |
| V-10 | Every character/prop/environment ID resolves to a bible; no unversioned invented visual details. |
| V-11 | Infant safety checks pass for SH-001–SH-006, including visible support and unobstructed face/airway. |
| V-12 | Every shot has at least one observable acceptance criterion and a non-empty unresolved-input list while status remains BLOCKED. |
| V-13 | Provider-specific camera controls, output settings, costs, rights and export assumptions remain UNKNOWN absent evidence. |
| V-14 | All shots and the batch manifest remain BLOCKED until the complete zero-cost/commercial/export/assembly gate and separate owner approval pass. |

## Failure handling
A failed planning check blocks the affected shot and dependent handoffs. Correct the source package, update the continuity ledger and batch manifest, then rerun the entire episode checklist. Do not silently downgrade a failed criterion or claim media-level QA from text-only checks.
