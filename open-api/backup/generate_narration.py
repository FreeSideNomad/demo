"""
Generate narration audio for the OpenAPI modeling demo using OpenAI text-to-speech.

Prerequisites:
    pip install openai
    export OPEN_AI_API="sk-..."  # or ensure the variable is defined in your shell profile

Usage:
    python open-api/generate_narration.py

Outputs MP3 files in open-api/audio/.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import NamedTuple

from openai import OpenAI


class Segment(NamedTuple):
    slug: str
    filename: str
    text: str


SEGMENTS: tuple[Segment, ...] = (
    Segment(
        slug="00-blueprint",
        filename="00_blueprint.mp3",
        text=(
            "We start every contract design by writing the problem in plain language. "
            "This brief captures the banking accounts, transactions, and payment flows we want, "
            "and keeps the ask grounded in a lightweight, demo-ready scope. "
            "By clarifying authentication and data expectations here, Copilot has everything it needs to stay on target."
        ),
    ),
    Segment(
        slug="01-plan",
        filename="01_plan.mp3",
        text=(
            "Instead of jumping straight to YAML, we ask Copilot to produce a plan. "
            "That plan structures the work: define metadata, model accounts and transactions, "
            "set up payment workflows, and verify the output. "
            "This step proves Copilot understands our intent before it touches the spec."
        ),
    ),
    Segment(
        slug="02-feedback",
        filename="02_feedback.mp3",
        text=(
            "A quick review shows the plan is close, but we still need pagination metadata and robust error modeling. "
            "We drop that feedback into Copilot, and it updates the steps and acceptance criteria. "
            "This is where human judgment keeps the model aligned with real integration needs."
        ),
    ),
    Segment(
        slug="03-generate",
        filename="03_generate.mp3",
        text=(
            "With the plan locked, Copilot generates spec slash banking dash api dot yaml. "
            "Notice how it reuses schemas for accounts, transactions, and payments, and embeds approachable examples. "
            "The structure mirrors the steps we approved, so every section is easy to audit and extend later."
        ),
    ),
    Segment(
        slug="04-validate",
        filename="04_validate.mp3",
        text=(
            "Finally, we validate the YAML in Swagger Editor. "
            "A clean load confirms the contract is sound. "
            "We call out the remaining manual checks—naming, field descriptions, authentication notes—"
            "so stakeholders know exactly what to review next."
        ),
    ),
)


def main() -> None:
    api_key = os.environ.get("OPEN_AI_API")
    if not api_key:
        raise RuntimeError(
            "OPEN_AI_API is not set. Source your shell profile (e.g., `source ~/.zshrc`) "
            "or export the variable before running this script."
        )

    client = OpenAI(api_key=api_key)
    output_dir = Path(__file__).parent / "audio"
    output_dir.mkdir(parents=True, exist_ok=True)

    for segment in SEGMENTS:
        output_path = output_dir / segment.filename
        print(f"Generating {segment.slug} -> {output_path}")
        with client.audio.speech.with_streaming_response.create(
            model="gpt-4o-mini-tts",
            voice="alloy",
            input=segment.text,
            format="mp3",
        ) as response:
            response.stream_to_file(output_path)

    print("All narration segments generated.")


if __name__ == "__main__":
    main()
