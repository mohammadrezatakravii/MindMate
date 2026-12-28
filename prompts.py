from pathlib import Path

VERSIONS = ("v1", "v2", "v3")

def load_prompt(version):
    if version not in VERSIONS:
        raise ValueError("Unknown version")
    return (Path(__file__).parent / f"prompt_{version}.txt").read_text(encoding="utf-8").strip()
