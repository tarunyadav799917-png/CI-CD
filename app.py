#
#!/usr/bin/env python3

import subprocess
import sys
from pathlib import Path


def run_linting():
    print("Starting Python code linting...")

    # Check whether Flake8 is installed
    try:
        subprocess.run(
            [sys.executable, "-m", "flake8", "--version"],
            check=True,
            capture_output=True,
            text=True
        )
    except subprocess.CalledProcessError:
        print("Installing Flake8...")
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "flake8"],
            check=True
        )

    # Find Python files, excluding virtual environments and Git folders
    excluded_dirs = {
        ".git",
        ".venv",
        "venv",
        "__pycache__",
        "site-packages"
    }

    python_files = [
        str(file)
        for file in Path(".").rglob("*.py")
        if not any(part in excluded_dirs for part in file.parts)
    ]

    if not python_files:
        print("No Python files found.")
        return 0

    print(f"Found {len(python_files)} Python files.")

    # Run Flake8
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "flake8",
            "--max-line-length=120",
            *python_files
        ]
    )

    if result.returncode == 0:
        print("Linting successful! No issues found.")
    else:
        print("Linting failed!! Please fix the reported issues.")

    return result.returncode


if __name__ == "__main__":
    sys.exit(run_linting())
