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


def read_lf(path):
    # A Windows clone may check files out with CRLF; skill loaders expect LF frontmatter.
    return path.read_bytes().replace(b"\r\n", b"\n").decode("utf-8")


def build_zip():
    out = DIST / "ai9app-media-agent.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(SKILL.rglob("*")):
            if path.is_file():
                arcname = (pathlib.Path(SKILL.name) / path.relative_to(SKILL)).as_posix()
                info = zipfile.ZipInfo(arcname, date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                z.writestr(info, read_lf(path).encode("utf-8"))
    return out


def build_bundle():
    skill = read_lf(SKILL / "SKILL.md")
    body = re.sub(r"\A---\n.*?\n---\n", "", skill, flags=re.S).strip()
    parts = [
        "# AI9app AI Media Agent: complete skill in one file\n\n"
        "Use this file with any AI agent that takes a single instruction or knowledge document. "
        "Where it says `references/<file>.md`, the section with that name below is meant.\n",
        body,
    ]
    for name in REFERENCE_ORDER:
        text = read_lf(SKILL / "references" / name).strip()
        parts.append(f"<!-- references/{name} -->\n\n{text}")
    out = DIST / "ai9app-media-agent-full.md"
    out.write_bytes(("\n\n---\n\n".join(parts) + "\n").encode("utf-8"))
    return out


if __name__ == "__main__":
    DIST.mkdir(exist_ok=True)
    missing = [n for n in REFERENCE_ORDER if not (SKILL / "references" / n).exists()]
    extra = sorted(p.name for p in (SKILL / "references").glob("*.md") if p.name not in REFERENCE_ORDER)
    if missing or extra:
        raise SystemExit(f"Update REFERENCE_ORDER. Missing: {missing} Not listed: {extra}")
    for path in (build_zip(), build_bundle()):
        print(f"{path.relative_to(ROOT)}  {path.stat().st_size:,} bytes")
