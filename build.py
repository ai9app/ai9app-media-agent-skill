"""Rebuild dist/: the skill zip and the single-file bundle. Run: python build.py"""
import pathlib
import re
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
SKILL = ROOT / "ai9app-media-agent"
DIST = ROOT / "dist"
REFERENCE_ORDER = [
    "page-map.md",
    "workflows.md",
    "references-and-tags.md",
    "ai-drama-and-characters.md",
    "limits-and-troubleshooting.md",
]


def build_zip():
    out = DIST / "ai9app-media-agent.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(SKILL.rglob("*")):
            if path.is_file():
                z.write(path, (pathlib.Path(SKILL.name) / path.relative_to(SKILL)).as_posix())
    return out


def build_bundle():
    skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    body = re.sub(r"\A---\n.*?\n---\n", "", skill, flags=re.S).strip()
    parts = [
        "# AI9app AI Media Agent: complete skill in one file\n\n"
        "Use this file with any AI agent that takes a single instruction or knowledge document. "
        "Where it says `references/<file>.md`, the section with that name below is meant.\n",
        body,
    ]
    for name in REFERENCE_ORDER:
        text = (SKILL / "references" / name).read_text(encoding="utf-8").strip()
        parts.append(f"<!-- references/{name} -->\n\n{text}")
    out = DIST / "ai9app-media-agent-full.md"
    out.write_text("\n\n---\n\n".join(parts) + "\n", encoding="utf-8")
    return out


if __name__ == "__main__":
    DIST.mkdir(exist_ok=True)
    missing = [n for n in REFERENCE_ORDER if not (SKILL / "references" / n).exists()]
    extra = sorted(p.name for p in (SKILL / "references").glob("*.md") if p.name not in REFERENCE_ORDER)
    if missing or extra:
        raise SystemExit(f"Update REFERENCE_ORDER. Missing: {missing} Not listed: {extra}")
    for path in (build_zip(), build_bundle()):
        print(f"{path.relative_to(ROOT)}  {path.stat().st_size:,} bytes")
