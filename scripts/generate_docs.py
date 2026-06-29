#!/usr/bin/env python3
"""Generate AGENTS.md and profile/README.md from shared data + templates.

Usage:
    python scripts/generate_docs.py          # Generate both files
    python scripts/generate_docs.py --check  # Check if files are up-to-date (CI mode)
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    import yaml
    from jinja2 import Environment, FileSystemLoader
except ImportError:
    print(
        "Missing dependencies. Install with:\n"
        "  pip install pyyaml jinja2\n",
        file=sys.stderr,
    )
    sys.exit(1)

ROOT = Path(__file__).resolve().parent.parent
SHARED_DATA = ROOT / "shared" / "data.yml"
TEMPLATES_DIR = ROOT / "templates"
OUTPUTS = {
    "AGENTS.md.j2": ROOT / "AGENTS.md",
    "profile-README.md.j2": ROOT / "profile" / "README.md",
}

STATUS_MAP = {
    "live": "\U0001F7E2 Live",
    "beta": "\U0001F7E1 Beta",
    "building": "\U0001F527 Building",
}

STATUS_LABEL = {
    "live": "Live",
    "beta": "Beta",
    "building": "Building",
}


def load_data() -> dict:
    with open(SHARED_DATA, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def build_context(data: dict) -> dict:
    return {
        "org": data["organization"],
        "urls": data["urls"],
        "products": data["products"],
        "tech_stack": data["tech_stack"],
        "design": data["design_system"],
        "infra": data["infrastructure"],
        "deployment": data["deployment"],
        "status_map": STATUS_MAP,
        "status_label": STATUS_LABEL,
    }


def render_templates(context: dict) -> dict[str, str]:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        keep_trailing_newline=True,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    results = {}
    for template_name, output_path in OUTPUTS.items():
        template = env.get_template(template_name)
        rendered = template.render(**context)
        results[str(output_path)] = rendered
    return results


def write_outputs(rendered: dict[str, str]) -> None:
    for path_str, content in rendered.items():
        path = Path(path_str)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"  Generated: {path.relative_to(ROOT)}")


def check_outputs(rendered: dict[str, str]) -> bool:
    all_ok = True
    for path_str, expected in rendered.items():
        path = Path(path_str)
        if not path.exists():
            print(f"  MISSING: {path.relative_to(ROOT)}")
            all_ok = False
            continue
        current = path.read_text(encoding="utf-8")
        if current != expected:
            print(f"  OUT OF DATE: {path.relative_to(ROOT)}")
            all_ok = False
        else:
            print(f"  OK: {path.relative_to(ROOT)}")
    return all_ok


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate docs from shared data + templates."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check if generated files are up-to-date (exit 1 if not).",
    )
    args = parser.parse_args()

    data = load_data()
    context = build_context(data)
    rendered = render_templates(context)

    if args.check:
        print("Checking generated docs...")
        if check_outputs(rendered):
            print("\nAll docs are up-to-date.")
        else:
            print(
                "\nDocs are out of date! Run 'python scripts/generate_docs.py' "
                "to regenerate.",
                file=sys.stderr,
            )
            sys.exit(1)
    else:
        print("Generating docs from shared/data.yml...")
        write_outputs(rendered)
        print("\nDone! Both docs generated from single source of truth.")


if __name__ == "__main__":
    main()
