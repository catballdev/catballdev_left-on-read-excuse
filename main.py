"""Entry program for the 'Left on Read, One Sentence: Your Funniest Excuse' competition.

Reads the single-sentence entry from ``line.txt`` next to this script and writes
a deterministic, world-readable copy to ``entry.txt`` in ``MAKEFUN_OUTPUT_DIR``
(defaulting to ``/output``).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to ``/output``."""
    # Honor MAKEFUN_OUTPUT_DIR when non-empty so local and judge runs stay configurable.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy ``line.txt`` deterministically to ``entry.txt`` in the output directory."""
    # Resolve line.txt relative to this script so execution from any cwd works.
    base_dir = Path(__file__).resolve().parent
    source_path = base_dir / "line.txt"
    entry_bytes = source_path.read_bytes()

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy raw UTF-8 bytes verbatim and make entry.txt world-readable (0644).
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
