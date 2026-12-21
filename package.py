"""Build an Adonis Mods page ZIP from the tracked payload."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
PAYLOAD = ROOT / "adonis"


def package(destination: Path) -> None:
    manifest = json.loads((PAYLOAD / "mod.json").read_text(encoding="utf-8"))
    expected = json.loads((PAYLOAD / "models.json").read_text(encoding="utf-8"))
    names = {p.stem for p in (PAYLOAD / "models").glob("*.DAT")}
    if len(expected) != 52 or names != set(expected):
        raise ValueError("The 52 model files do not match models.json")
    for name, digest in expected.items():
        actual = hashlib.sha256((PAYLOAD / "models" / f"{name}.DAT").read_bytes()).hexdigest()
        if digest != actual:
            raise ValueError(f"Model hash mismatch: {name}")

    destination.mkdir(parents=True, exist_ok=True)
    archive = destination / f"Adonis-{manifest['version']}.zip"
    files = [PAYLOAD / name for name in (
        "mod.json", "install.py", "wardrobe.lua", "README.md", "models.json"
    )]
    files.extend(PAYLOAD / "models" / f"{name}.DAT" for name in sorted(expected))
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as output:
        for path in sorted(files):
            output.write(path, path.relative_to(PAYLOAD).as_posix())

    checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
    (destination / "SHA256.txt").write_text(f"{checksum}  {archive.name}\n", encoding="ascii")
    print(archive)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT)
    package(parser.parse_args().output)
