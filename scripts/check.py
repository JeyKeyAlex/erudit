"""Run every static check and the tests; report all failures at once."""

import subprocess
import sys

STEPS = [
    ("format", ["ruff", "format", "--check", "."], "uv run ruff format ."),
    ("lint", ["ruff", "check", "."], "uv run ruff check --fix ."),
    ("types", ["mypy"], "fix the type errors listed above"),
    ("tests", ["pytest", "-q"], "fix the failing tests listed above"),
]


def main() -> int:
    failed: list[str] = []
    for name, args, fix in STEPS:
        print(f"== {name}", flush=True)
        if subprocess.run([sys.executable, "-m", *args]).returncode != 0:
            failed.append(f"{name}: {fix}")
    if failed:
        print("\nCHECK FAILED", *failed, sep="\n  ")
        return 1
    print("\nCHECK PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
