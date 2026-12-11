#!/usr/bin/env python3
"""Small, dependency-free checks for the AI Game Factory repository."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "README.md",
    "AI_INSTRUCTIONS.md",
    "CONTRIBUTING.md",
    "Documentation/ARCHITECTURE.md",
    "Documentation/ROADMAP.md",
    "Documentation/TESTING.md",
    "Documentation/SECURITY.md",
    "Templates/Unity-2D/README.md",
    "Templates/Unity-3D/README.md",
    "Templates/Godot-Experimental/README.md",
    "Shared-Systems/README.md",
    "Automation/README.md",
)

def main() -> int:
    missing = []
    empty = []
    for relative in REQUIRED_FILES:
        path = ROOT / relative
        if not path.is_file():
            missing.append(relative)
        elif not path.read_text(encoding="utf-8").strip():
            empty.append(relative)

    if missing or empty:
        if missing:
            print("Missing required files:")
            for item in missing:
                print(f"  - {item}")
        if empty:
            print("Empty required files:")
            for item in empty:
                print(f"  - {item}")
        return 1

    print(f"Repository structure validation passed ({len(REQUIRED_FILES)} required files checked).")
    return 0

if __name__ == "__main__":
    sys.exit(main())
