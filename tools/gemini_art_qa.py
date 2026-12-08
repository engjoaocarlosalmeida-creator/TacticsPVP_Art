"""Tactics-PvP Art Direction & Pipeline QA Auditor using the Gemini API.

Evaluates 2D character concepts, 3-view sheets, and props against
Design/Pipeline/AI_ART_RULESET.yaml and Design/Classes/CLASS_VISUAL_SPECS.md
using the Gemini Interactions API (`google-genai` SDK) with structured JSON output.
"""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import sys
from pathlib import Path
from typing import Any

DEFAULT_MODEL = "gemini-4-hydrogen"
REPO_ROOT = Path(__file__).resolve().parent.parent
RULESET_PATH = REPO_ROOT / "Design" / "Pipeline" / "AI_ART_RULESET.yaml"
CLASS_SPECS_PATH = REPO_ROOT / "Design" / "Classes" / "CLASS_VISUAL_SPECS.md"

QA_RESPONSE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "overall_pass": {"type": "boolean"},
        "score": {"type": "integer"},
        "detected_archetype": {"type": "string"},
        "summary": {"type": "string"},
        "checks": {
            "type": "object",
            "properties": {
                "unarmed_hands": {
                    "type": "object",
                    "properties": {
                        "passed": {"type": "boolean"},
                        "note": {"type": "string"},
                    },
                    "required": ["passed", "note"],
                },
                "a_pose_readability": {
                    "type": "object",
                    "properties": {
                        "passed": {"type": "boolean"},
                        "note": {"type": "string"},
                    },
                    "required": ["passed", "note"],
                },
                "dynamic_team_paint_zones": {
                    "type": "object",
                    "properties": {
                        "passed": {"type": "boolean"},
                        "zone_count": {"type": "integer"},
                        "note": {"type": "string"},
                    },
                    "required": ["passed", "zone_count", "note"],
                },
                "color_and_saturation": {
                    "type": "object",
                    "properties": {
                        "passed": {"type": "boolean"},
                        "note": {"type": "string"},
                    },
                    "required": ["passed", "note"],
                },
                "clean_background_and_no_baked_vfx": {
                    "type": "object",
                    "properties": {
                        "passed": {"type": "boolean"},
                        "note": {"type": "string"},
                    },
                    "required": ["passed", "note"],
                },
                "shape_language_and_silhouette": {
                    "type": "object",
                    "properties": {
                        "passed": {"type": "boolean"},
                        "note": {"type": "string"},
                    },
                    "required": ["passed", "note"],
                },
            },
            "required": [
                "unarmed_hands",
                "a_pose_readability",
                "dynamic_team_paint_zones",
                "color_and_saturation",
                "clean_background_and_no_baked_vfx",
                "shape_language_and_silhouette",
            ],
        },
        "recommended_prompt_fixes": {
            "type": "array",
            "items": {"type": "string"},
        },
    },
    "required": [
        "overall_pass",
        "score",
        "detected_archetype",
        "summary",
        "checks",
        "recommended_prompt_fixes",
    ],
}


def _load_project_context() -> str:
    """Load art ruleset and class visual specs from the repository when available."""
    sections: list[str] = []
    if RULESET_PATH.is_file():
        sections.append(f"### AI_ART_RULESET.yaml\n{RULESET_PATH.read_text(encoding='utf-8')}")
    if CLASS_SPECS_PATH.is_file():
        sections.append(f"### CLASS_VISUAL_SPECS.md\n{CLASS_SPECS_PATH.read_text(encoding='utf-8')}")
    return "\n\n".join(sections)


def _encode_image(image_path: Path) -> tuple[str, str]:
    """Read an image file and return (base64_data, mime_type)."""
    mime_type, _ = mimetypes.guess_type(str(image_path))
    if mime_type not in {"image/png", "image/jpeg", "image/webp"}:
        mime_type = "image/png"
    data = base64.b64encode(image_path.read_bytes()).decode("utf-8")
    return data, mime_type


def build_prompt(archetype: str, context_text: str) -> str:
    """Build the art-direction QA prompt grounded in Tactics-PvP rules."""
    return (
        "You are the Lead Art Director and 3D Pipeline QA Auditor for Tactics-PvP.\n"
        "Inspect the attached 2D concept / character sheet / prop image and evaluate its "
        "compliance with the project's art direction and 3D conversion pipeline rules.\n\n"
        f"Target archetype/asset type specified by user: {archetype}\n\n"
        "Key pipeline requirements to verify:\n"
        "1. unarmed_hands: Hands must be completely empty (no weapons, shields, bows, or staffs) "
        "because Godot attaches weapons dynamically via sockets.\n"
        "2. a_pose_readability: For characters, arms must be separated from the torso in a clean "
        "functional A-pose suitable for Hunyuan3D + Mixamo auto-rigging. (For props, mark passed=true "
        "if the object is cleanly isolated and centered.)\n"
        "3. dynamic_team_paint_zones: Characters must have 2 to 3 distinct neutral light desaturated "
        "fabric/leather zones (e.g. raw linen or light gray) for runtime team-color masking in Godot.\n"
        "4. color_and_saturation: Dark cold ancient palette (~45% avg saturation), 60% neutral base / "
        "30% class material / 10% accent, weathered materials (80% worn / 20% aged), no neon or rainbow colors.\n"
        "5. clean_background_and_no_baked_vfx: Plain solid muted dusty magenta (#9E6B8E) or clean flat "
        "background with no scenery, floor shadows, glowing auras, or baked magic particles.\n"
        "6. shape_language_and_silhouette: Strong readable silhouette matching the archetype "
        "(Tank=Square/Massive, Assassin/Archer=Triangle/Angular, Arcanist/Support=Circle/Astral symmetrical, "
        "Undead=controlled asymmetry).\n\n"
        "Provide concise, actionable `recommended_prompt_fixes` for ComfyUI Box 1 ('1. O Que Gerar') "
        "if any check fails.\n\n"
        f"Project reference documents:\n{context_text}"
    )


def audit_image(
    image_path: Path,
    archetype: str = "auto",
    model: str = DEFAULT_MODEL,
) -> dict[str, Any]:
    """Run Gemini multimodal QA on a single image and return parsed JSON results."""
    if not os.environ.get("GEMINI_API_KEY"):
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Export GEMINI_API_KEY in your environment before running."
        )

    try:
        from google import genai
    except ImportError as exc:
        raise RuntimeError(
            "google-genai is not installed. Run: pip install -r tools/requirements_gemini.txt"
        ) from exc

    image_b64, mime_type = _encode_image(image_path)
    prompt = build_prompt(archetype=archetype, context_text=_load_project_context())

    client = genai.Client()
    interaction = client.interactions.create(
        model=model,
        input=[
            {"type": "text", "text": prompt},
            {"type": "image", "data": image_b64, "mime_type": mime_type},
        ],
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": QA_RESPONSE_SCHEMA,
        },
    )

    if not interaction.output_text:
        raise RuntimeError("Gemini API returned an empty response.")

    return json.loads(interaction.output_text)


def _print_report(report: dict[str, Any], image_path: Path) -> None:
    """Print a human-readable QA summary to stdout."""
    status = "PASS" if report.get("overall_pass") else "FAIL"
    print(f"\n=== Tactics-PvP Gemini Art QA: {image_path.name} ===")
    print(
        f"Status: {status} | Score: {report.get('score', 0)}/100 | "
        f"Archetype: {report.get('detected_archetype', 'unknown')}"
    )
    print(f"Summary: {report.get('summary', '')}\n")

    checks = report.get("checks", {})
    for name, detail in checks.items():
        mark = "[PASS]" if detail.get("passed") else "[FAIL]"
        extra = f" (zones={detail['zone_count']})" if "zone_count" in detail else ""
        print(f"  {mark} {name}{extra}: {detail.get('note', '')}")

    fixes = report.get("recommended_prompt_fixes") or []
    if fixes:
        print("\nRecommended ComfyUI Box 1 Fixes:")
        for idx, fix in enumerate(fixes, start=1):
            print(f"  {idx}. {fix}")
    print()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Audit a Tactics-PvP 2D asset against AI_ART_RULESET.yaml using Gemini."
    )
    parser.add_argument("image", type=Path, help="Path to the PNG/JPG/WEBP image to audit.")
    parser.add_argument(
        "--archetype",
        default="auto",
        choices=["auto", "tank", "assassin", "arcanist", "undead", "prop"],
        help="Expected character archetype or asset type (default: auto).",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        help=f"Gemini model to use (default: {DEFAULT_MODEL}).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print raw JSON report to stdout.",
    )
    parser.add_argument(
        "--save-report",
        action="store_true",
        help="Save JSON report next to the image as <image>.qa.json.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    args = parse_args(argv)
    image_path = args.image.resolve()
    if not image_path.is_file():
        print(f"Error: Image not found: {image_path}", file=sys.stderr)
        return 2

    try:
        report = audit_image(image_path=image_path, archetype=args.archetype, model=args.model)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.save_report:
        out_path = image_path.with_suffix(image_path.suffix + ".qa.json")
        out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        _print_report(report, image_path)

    return 0 if report.get("overall_pass") else 3


if __name__ == "__main__":
    raise SystemExit(main())
