#!/usr/bin/env python3
"""Build client kits for every plugin, for Claude, ChatGPT, Microsoft 365 Copilot and paste-in use.

Usage:
  python3 scripts/build.py --out <empty folder> [--organization "Acme"] [--description "..."]
      [--event "..."] [--return-path "..."] [--due-date "..."] [--in-flight "..."]

The six fields fill the {PLACEHOLDERS} in the leader interview only. Any left out stay as
placeholders, and the interview asks the leader for them.

Output, under --out (plus install.md, the install steps for each tool):

  claude/<plugin>-plugin.zip             Claude: Plugins › Add › Upload plugin (all skills in one file)
  claude/<plugin>/<skill>.zip            Claude, one skill at a time (fallback)
  chatgpt/<plugin>-plugin.zip            ChatGPT: Plugins › Add › Upload plugin archive (all skills)
  chatgpt/skills/<skill>.zip             ChatGPT: Skills › Add › Upload (one skill at a time)
  copilot/<plugin>-cowork-plugin.zip     Copilot Cowork: Plugins › Cowork › Add › Upload (all skills)
  copilot/<plugin>-app-package.zip       Microsoft 365 admin center › Agents › Tools › Registry › Upload
  copilot/skills/<skill>.zip             Copilot Chat › Agents › Add › Upload skill (SKILL.md at zip root)
  guides/discovery-overview/00-setup-prompt.md, 01..05-*-guide.md, platforms.md
                                         any other tool: paste the setup prompt, add guide files
  guides/leadership-inventory/leader-interview-prompt.txt, combine-leader-briefs-guide.md
  guides/ai-integration-roadmap/fallback-prompt.md

The roadmap builder has Claude and Copilot versions only (its reference/ai-tool.md is written per
tool); ChatGPT users get the paste-in fallback prompt.
"""
import argparse
import json
import re
import shutil
import tempfile
import uuid
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLATFORMS = ROOT / "docs" / "platforms.md"
FRAMEWORK = ROOT / "docs" / "adopt-redesign-compete.md"
ICONS = ROOT / "assets" / "copilot"
PLUGINS = ROOT / "plugins"

NEEDS_PLATFORMS = {"discovery-setup", "discovery-synthesis"}
FILLED = {"leader-interview"}
ROADMAP = "ai-integration-roadmap-builder"
NATIVE_TOOLS = {  # plugin -> tools that get a native package
    "discovery-overview": {"claude", "chatgpt", "copilot"},
    "leadership-inventory": {"claude", "chatgpt", "copilot"},
    "ai-integration-roadmap": {"claude", "copilot"},
}
GUIDE_NAMES = {
    "discovery-direction": "01-direction-guide.md",
    "discovery-operating-model": "02-operating-model-guide.md",
    "discovery-work": "03-work-and-time-guide.md",
    "discovery-people-and-ai": "04-people-and-ai-guide.md",
    "discovery-synthesis": "05-summary-guide.md",
}
FIELDS = {
    "ORGANIZATION": "organization",
    "ORGANIZATION_DESCRIPTION": "description",
    "EVENT": "event",
    "RETURN_PATH": "return_path",
    "DUE_DATE": "due_date",
    "IN_FLIGHT": "in_flight",
}
DEVELOPER = {
    "name": "Dual Logic, Inc.",
    "websiteUrl": "https://duallogic.ai",
    "privacyUrl": "https://duallogic.ai/privacy/",
    "termsOfUseUrl": "https://duallogic.ai/terms/",
}
SKILL_MD_LIMIT = 20_000  # Microsoft's recommended maximum for a SKILL.md


def fill(text: str, values: dict) -> str:
    for key, attr in FIELDS.items():
        if values.get(attr):
            text = text.replace("{" + key + "}", values[attr])
    return text


def body(skill_md: Path) -> str:
    text = skill_md.read_text()
    if text.startswith("---"):
        text = text.split("---", 2)[2]
    return text.lstrip()


def stage_skill(src: Path, dest: Path, tool: str, values: dict) -> None:
    """Copy one skill folder into dest, ready for `tool`: fill placeholders, add platforms.md,
    pick the roadmap builder's ai-tool.md for the tool, drop per-tool variant folders."""
    shutil.copytree(src, dest, ignore=shutil.ignore_patterns(".DS_Store", "platform"))
    if src.name in FILLED:
        for f in dest.rglob("*.md"):
            f.write_text(fill(f.read_text(), values))
    if src.name in NEEDS_PLATFORMS:
        (dest / "reference").mkdir(exist_ok=True)
        shutil.copy(PLATFORMS, dest / "reference" / "platforms.md")
    if src.name == "discovery-synthesis":
        shutil.copy(FRAMEWORK, dest / "reference" / "adopt-redesign-compete.md")
    if src.name == ROADMAP and tool == "copilot":
        shutil.copy(src / "platform" / "copilot_cowork" / "reference" / "ai-tool.md",
                    dest / "reference" / "ai-tool.md")


def zip_dir(folder: Path, zpath: Path, prefix: str = "") -> None:
    zpath.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(folder.rglob("*")):
            if f.is_file():
                z.write(f, prefix + f.relative_to(folder).as_posix())


def plugin_meta(plugin: Path) -> dict:
    return json.loads((plugin / ".claude-plugin" / "plugin.json").read_text())


def codex_manifest(meta: dict) -> dict:
    return {
        "name": meta["name"],
        "version": meta["version"],
        "description": meta["description"],
        "author": meta["author"]["name"],
        "skills": "./skills/",
        "interface": {
            "displayName": meta["displayName"],
            "shortDescription": meta["description"][:200],
            "category": "Productivity",
        },
    }


def copilot_manifest(meta: dict, skills: list[str]) -> dict:
    full = meta["description"]
    return {
        "$schema": "https://developer.microsoft.com/json-schemas/teams/v1.31/MicrosoftTeams.schema.json",
        "manifestVersion": "1.31",
        "version": meta["version"],
        # Stable per plugin, so an update replaces the earlier upload instead of adding a second app.
        "id": str(uuid.uuid5(uuid.NAMESPACE_URL, f"https://duallogic.ai/plugins/{meta['name']}")),
        "developer": DEVELOPER,
        "name": {"short": meta["displayName"][:30], "full": f"Dual Logic {meta['displayName']}"[:100]},
        "description": {"short": full.split(":")[0][:80], "full": full[:4000]},
        "icons": {"color": "color.png", "outline": "outline.png"},
        "accentColor": "#1D63DC",
        "agentSkills": [{"folder": f"skills/{s}"} for s in skills],
    }


def build_native(out: Path, values: dict, warnings: list) -> None:
    for plugin in sorted(p for p in PLUGINS.iterdir() if p.is_dir()):
        meta = plugin_meta(plugin)
        skills = sorted(p for p in (plugin / "skills").iterdir() if p.is_dir())
        tools = NATIVE_TOOLS.get(plugin.name, {"claude"})
        for s in skills:
            size = len((s / "SKILL.md").read_text())
            if size > SKILL_MD_LIMIT and "copilot" in tools:
                warnings.append(f"{s.name}/SKILL.md is {size:,} characters (Copilot recommends under "
                                f"{SKILL_MD_LIMIT:,}).")
        for tool in sorted(tools):
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp) / plugin.name
                for s in skills:
                    stage_skill(s, root / "skills" / s.name, tool, values)
                if tool == "claude":
                    # One plugin file: Claude's Plugins › Add › Upload plugin installs all skills at once.
                    (root / ".claude-plugin").mkdir()
                    shutil.copy(plugin / ".claude-plugin" / "plugin.json", root / ".claude-plugin")
                    zip_dir(root, out / "claude" / f"{plugin.name}-plugin.zip")
                    shutil.rmtree(root / ".claude-plugin")
                    for s in skills:
                        zip_dir(root / "skills" / s.name, out / "claude" / plugin.name / f"{s.name}.zip",
                                prefix=f"{s.name}/")
                elif tool == "chatgpt":
                    (root / ".codex-plugin").mkdir()
                    (root / ".codex-plugin" / "plugin.json").write_text(
                        json.dumps(codex_manifest(meta), indent=2) + "\n")
                    (root / ".claude-plugin").mkdir()
                    shutil.copy(plugin / ".claude-plugin" / "plugin.json", root / ".claude-plugin")
                    zip_dir(root, out / "chatgpt" / f"{plugin.name}-plugin.zip")
                    for s in skills:
                        zip_dir(root / "skills" / s.name, out / "chatgpt" / "skills" / f"{s.name}.zip",
                                prefix=f"{s.name}/")
                elif tool == "copilot":
                    # One plugin file for Cowork (Plugins › Cowork › Add › Upload): Cowork converts a
                    # Claude-format plugin package. The app package below is the admin route.
                    (root / ".claude-plugin").mkdir()
                    shutil.copy(plugin / ".claude-plugin" / "plugin.json", root / ".claude-plugin")
                    zip_dir(root, out / "copilot" / f"{plugin.name}-cowork-plugin.zip")
                    shutil.rmtree(root / ".claude-plugin")
                    (root / "manifest.json").write_text(
                        json.dumps(copilot_manifest(meta, [s.name for s in skills]), indent=2) + "\n")
                    shutil.copy(ICONS / "color.png", root / "color.png")
                    shutil.copy(ICONS / "outline.png", root / "outline.png")
                    zip_dir(root, out / "copilot" / f"{plugin.name}-app-package.zip")
                    for s in skills:  # personal upload wants SKILL.md at the zip root
                        zip_dir(root / "skills" / s.name, out / "copilot" / "skills" / f"{s.name}.zip")


def build_guides(out: Path, values: dict) -> None:
    do = PLUGINS / "discovery-overview" / "skills"
    g = out / "guides" / "discovery-overview"
    g.mkdir(parents=True)
    (g / "00-setup-prompt.md").write_text(
        "Paste everything below into a new chat (not inside a project) and send it.\n\n---\n\n"
        "Please run this setup conversation with me. There is no reference/platforms.md here: use the "
        "platform summary at the end of this message instead.\n\n" + body(do / "discovery-setup" / "SKILL.md"))
    for folder, fname in GUIDE_NAMES.items():
        (g / fname).write_text(body(do / folder / "SKILL.md").replace("reference/", ""))
    shutil.copy(PLATFORMS, g / "platforms.md")
    shutil.copy(FRAMEWORK, g / "adopt-redesign-compete.md")
    shutil.copy(do / "discovery-synthesis" / "reference" / "operating-model-template.html",
                g / "operating-model-template.html")
    shutil.copy(do / "discovery-synthesis" / "reference" / "build_deck.py", g / "build_deck.py")

    li = PLUGINS / "leadership-inventory"
    g = out / "guides" / "leadership-inventory"
    g.mkdir(parents=True)
    m = re.search(r"```text\n(.*?)\n```", (li / "leader-interview-prompt.md").read_text(), re.S)
    (g / "leader-interview-prompt.txt").write_text(fill(m.group(1), values) + "\n")
    (g / "combine-leader-briefs-guide.md").write_text(body(li / "skills" / "combine-leader-briefs" / "SKILL.md"))

    g = out / "guides" / "ai-integration-roadmap"
    g.mkdir(parents=True)
    shutil.copy(PLUGINS / "ai-integration-roadmap" / "skills" / ROADMAP / "fallback-prompt.md", g)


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

    warnings: list[str] = []
    build_native(out, args, warnings)
    build_guides(out, args)
    shutil.copy(ROOT / "docs" / "install.md", out / "install.md")

    left = [k for k in FIELDS if "{" + k + "}" in fill(
        (PLUGINS / "leadership-inventory/skills/leader-interview/SKILL.md").read_text(), args)]
    print("Leader interview fields left for the interview to ask:", ", ".join(left) or "none")
    for w in warnings:
        print("WARNING:", w)
    print(f"Built {out}")


if __name__ == "__main__":
    main()
