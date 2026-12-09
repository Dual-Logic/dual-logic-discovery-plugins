#!/usr/bin/env python3
"""Build the client kits for both plugins.

Usage:
  python3 scripts/build.py [--out dist] [--organization "Acme"] [--description "..."] [--event "..."]
                           [--return-path "..."] [--due-date "..."] [--in-flight "..."]

Writes, under --out (default ./dist):

  discovery-overview/
    claude/<skill>.zip              one zip per skill, for Claude's Customize › Skills › Upload
    guides/00-setup-prompt.md       paste into a normal chat to start (any platform)
    guides/01-direction-guide.md .. 05-summary-guide.md   files to add to the project
    guides/discovery-guides.md      all five guides in one file (ChatGPT Free: 5-file limit)
    guides/platforms.md             the platform guide
  leadership-inventory/
    claude/<skill>.zip
    leader-interview-prompt.txt     paste-in prompt for any platform
    guides/combine-leader-briefs-guide.md

The six leader-interview fields fill {PLACEHOLDERS} in the leader interview only. Any left out stay as
placeholders, and the interview asks the leader for them.
"""
import argparse
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLATFORMS = ROOT / "docs" / "platforms.md"
DO = ROOT / "plugins" / "discovery-overview" / "skills"
LI = ROOT / "plugins" / "leadership-inventory"

GUIDES = [  # skill folder -> portable file name
    ("discovery-direction", "01-direction-guide.md"),
    ("discovery-operating-model", "02-operating-model-guide.md"),
    ("discovery-work", "03-work-and-time-guide.md"),
    ("discovery-people-and-ai", "04-people-and-ai-guide.md"),
    ("discovery-synthesis", "05-summary-guide.md"),
]
NEEDS_PLATFORMS = {"discovery-setup", "discovery-synthesis"}

FIELDS = {
    "ORGANIZATION": "organization",
    "ORGANIZATION_DESCRIPTION": "description",
    "EVENT": "event",
    "RETURN_PATH": "return_path",
    "DUE_DATE": "due_date",
    "IN_FLIGHT": "in_flight",
}


def fill(text: str, values: dict) -> str:
    for key, attr in FIELDS.items():
        if values.get(attr):
            text = text.replace("{" + key + "}", values[attr])
    return text


def body(skill_md: Path) -> str:
    """SKILL.md without its frontmatter."""
    text = skill_md.read_text()
    if text.startswith("---"):
        text = text.split("---", 2)[2]
    return text.lstrip()


def zip_skill(src: Path, dest_zip: Path, values: dict | None = None) -> None:
    """Zip a skill folder as <name>/..., adding reference/platforms.md where needed."""
    name = src.name
    with zipfile.ZipFile(dest_zip, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            if f.is_dir() or f.name == ".DS_Store":
                continue
            arc = f"{name}/{f.relative_to(src)}"
            if values is not None and f.suffix == ".md":
                z.writestr(arc, fill(f.read_text(), values))
            else:
                z.write(f, arc)
        if name in NEEDS_PLATFORMS:
            z.write(PLATFORMS, f"{name}/reference/platforms.md")


def build_discovery(out: Path) -> None:
    base = out / "discovery-overview"
    claude, guides = base / "claude", base / "guides"
    claude.mkdir(parents=True)
    guides.mkdir(parents=True)

    for skill in sorted(p for p in DO.iterdir() if p.is_dir()):
        zip_skill(skill, claude / f"{skill.name}.zip")

    setup = body(DO / "discovery-setup" / "SKILL.md")
    (guides / "00-setup-prompt.md").write_text(
        "Paste everything below into a new chat (not inside a project) and send it.\n\n---\n\n"
        "Please run this setup conversation with me. Where it mentions reference/platforms.md, use "
        "the platform summary at the end.\n\n" + setup
    )

    combined = ["# Discovery Overview: conversation guides\n",
                "One file holding all five guides. Use it when your project can't hold many files.\n"]
    for folder, fname in GUIDES:
        text = body(DO / folder / "SKILL.md").replace("reference/platforms.md", "platforms.md")
        (guides / fname).write_text(text)
        combined.append(f"\n\n<!-- ===== {fname} ===== -->\n\n{text}")
    (guides / "discovery-guides.md").write_text("".join(combined))
    shutil.copy(PLATFORMS, guides / "platforms.md")


def build_leadership(out: Path, values: dict) -> None:
    base = out / "leadership-inventory"
    claude, guides = base / "claude", base / "guides"
    claude.mkdir(parents=True)
    guides.mkdir(parents=True)

    zip_skill(LI / "skills" / "leader-interview", claude / "leader-interview.zip", values)
    zip_skill(LI / "skills" / "combine-leader-briefs", claude / "combine-leader-briefs.zip")

    m = re.search(r"```text\n(.*?)\n```", (LI / "leader-interview-prompt.md").read_text(), re.S)
    (base / "leader-interview-prompt.txt").write_text(fill(m.group(1), values) + "\n")
    (guides / "combine-leader-briefs-guide.md").write_text(
        body(LI / "skills" / "combine-leader-briefs" / "SKILL.md"))

    left = sorted(k for k in FIELDS
                  if "{" + k + "}" in fill((LI / "skills/leader-interview/SKILL.md").read_text(), values))
    print("Leader interview fields left for the interview to ask:", ", ".join(left) or "none")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=str(ROOT / "dist"))
    for attr in FIELDS.values():
        p.add_argument("--" + attr.replace("_", "-"))
    args = vars(p.parse_args())
    out = Path(args.pop("out")).expanduser().resolve()
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f"{out} is not empty. Choose a new --out folder.")
    out.mkdir(parents=True, exist_ok=True)

    build_discovery(out)
    build_leadership(out, args)
    print(f"Built {out}")


if __name__ == "__main__":
    main()
