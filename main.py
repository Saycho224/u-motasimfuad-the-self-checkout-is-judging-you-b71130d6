"""Write the self-checkout entry line to the output directory.

Reads only MAKEFUN_OUTPUT_DIR from the environment (as a path).
Copies entry.txt next to this script into <output>/entry.txt and
verifies the copy by size and sha256.
"""

import hashlib
import os
import shutil
from pathlib import Path


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    text = source.read_text(encoding="utf-8")
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    shutil.copyfile(source, target)
    assert target.stat().st_size == source.stat().st_size, "size mismatch"
    assert sha256_of(target) == sha256_of(source), "sha256 mismatch"
    print(f"wrote {target} ({target.stat().st_size} bytes, "
          f"sha256 {sha256_of(target)})")


if __name__ == "__main__":
    main()
