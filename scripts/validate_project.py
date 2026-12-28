#!/usr/bin/env python3
"""Dependency-free integrity checks for Animated Story Studio project docs."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "PROJECT_STATE.md",
    "TODO.md",
    "ROADMAP.md",
    "docs/PROJECT_CONTEXT.md",
    "docs/RESEARCH.md",
    "docs/CONTENT_POLICY.md",
    "docs/WORKFLOW.md",
    "docs/CHATGPT_HANDOFF.md",
    "prompts/NEXT_STEP.md",
    "stories/CATALOGUE.md",
]

def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)

for relative in REQUIRED:
    path = ROOT / relative
    if not path.is_file():
        fail(f"required project file is missing: {relative}")
    if not path.read_text(encoding="utf-8").strip():
        fail(f"required project file is empty: {relative}")

prompt = (ROOT / "prompts/NEXT_STEP.md").read_text(encoding="utf-8")
for marker in (
    "Continue Animated Story Studio development:",
    "https://github.com/amirali4602/animated-story-studio",
    "MANDATORY FIRST ACTIONS",
    "PERMANENT CONSTRAINTS",
    "MANDATORY END-OF-SESSION DELIVERABLE",
):
    if marker not in prompt:
        fail(f"next-session prompt is missing required marker: {marker}")

if prompt.count("```") < 2:
    fail("next-session prompt must contain a fenced, copyable prompt")

print(f"PASS: {len(REQUIRED)} required project files exist and are non-empty.")
print("PASS: prompts/NEXT_STEP.md contains the required handoff sections.")
