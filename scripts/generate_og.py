#!/usr/bin/env python3
"""Generate 1200x630 Open Graph cards for the public site."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "og"
W, H = 1200, 630
NAVY = (11, 31, 58)
NAVY2 = (22, 52, 92)
CREAM = (247, 245, 240)
RED = (200, 16, 46)
INK = (20, 33, 58)
MUTED = (85, 97, 122)
WHITE = (255, 255, 255)
PINK = (243, 185, 194)

FONT_BOLD = "/usr/share/fonts/truetype/macos/Inter-Bold.ttf"
FONT_MED = "/usr/share/fonts/truetype/macos/Inter-Medium.ttf"
FONT_REG = "/usr/share/fonts/truetype/macos/Inter-Regular.ttf"

CARDS = [
    {
        "file": "home.png",
        "kicker": "FREE TOOLS",
        "title": "Free AI Tools and Grok Bot Templates",
        "sub": "Phone-first tools from Russell A Kaplan Jr",
    },
    {
        "file": "blocklist-checker.png",
        "kicker": "FREE TOOL",
        "title": "X AI-Reply Blocklist Checker",
        "sub": "Check a handle across three public lists",
    },
    {
        "file": "algo-simulator.png",
        "kicker": "FREE TOOL",
        "title": "X Algorithm Score Simulator",
        "sub": "Move predicted scores for one reader",
    },
    {
        "file": "monetization-check.png",
        "kicker": "FREE TOOL",
        "title": "Monetization Pause Risk Self-Check",
        "sub": "Eight habit checks and a local draft scan",
    },
    {
        "file": "bot-picker.png",
        "kicker": "FREE TOOL",
        "title": "Which Grok Bot Should You Build First",
        "sub": "A 30-second picker for a starter bot",
    },
    {
        "file": "first-14-days.png",
        "kicker": "FREE TOOL",
        "title": "Grok Bot First 14 Days",
        "sub": "A phone-only starter plan for one bot",
    },
    {
        "file": "algo-diffs.png",
        "kicker": "FREE TOOL",
        "title": "X Algorithm Commit Changelog",
        "sub": "Verified public ranking commits",
    },
    {
        "file": "unslop-checker.png",
        "kicker": "FREE TOOL",
        "title": "Anti-Slop and Scroll-Stop Checker",
        "sub": "Paste a draft and flag stock filler",
    },
    {
        "file": "elemental-skills.png",
        "kicker": "FREE PACK",
        "title": "3 Elemental Skills Starter Pack",
        "sub": "Copy three phone-ready Grok Bot skills",
    },
    {
        "file": "memory-card.png",
        "kicker": "FREE TOOL",
        "title": "Project Memory Card Maker",
        "sub": "Six short fields for any new AI chat",
    },
    {
        "file": "rules-trim-checker.png",
        "kicker": "FREE TOOL",
        "title": "Agent Rules and Skills Trim Checker",
        "sub": "Paste rules and get a lean or bloated grade",
    },
    {
        "file": "bot-auditor.png",
        "kicker": "FREE TOOL",
        "title": "Nightly Bot Auditor",
        "sub": "A quiet nightly check for your bots",
    },
    {
        "file": "claude-pack.png",
        "kicker": "FREE TOOL",
        "title": "Claude Project Pack Maker",
        "sub": "Voice, pillars, hooks, assets, and CLAUDE.md",
    },
    {
        "file": "ai-backup-checklist.png",
        "kicker": "FREE TOOL",
        "title": "AI Tool Backup Checklist",
        "sub": "Map each bot and name a backup you can test",
    },
    {
        "file": "bot-builder.png",
        "kicker": "FREE TOOL",
        "title": "Cross-Platform Bot and Gem Builder",
        "sub": "One bot setup and four paste-ready outputs",
    },
    {
        "file": "draft-checker.png",
        "kicker": "FREE TOOL",
        "title": "X Draft Checker",
        "sub": "Paste a draft on your phone for instant checks",
    },
    {
        "file": "routine-planner.png",
        "kicker": "FREE TOOL",
        "title": "Routine and Quiet-Hours Planner",
        "sub": "See weekly run load and pick quiet hours",
    },
    {
        "file": "templates.png",
        "kicker": "FREE TOOL",
        "title": "Template and Starter Directory",
        "sub": "Search free bot setups, kits, and tools",
    },
    {
        "file": "approval-gate-builder.png",
        "kicker": "FREE TOOL",
        "title": "Approval-Gate Builder",
        "sub": "Set spend caps and hard blocks on your phone",
    },
    {
        "file": "ai-stack-splitter.png",
        "kicker": "FREE TOOL",
        "title": "AI Stack Splitter",
        "sub": "Split jobs across paid and free AI plans",
    },
    {
        "file": "paste-scrubber.png",
        "kicker": "FREE TOOL",
        "title": "Local-Only AI Paste Scrubber",
        "sub": "Redact secrets and fix Shift-JIS CSV files",
    },
    {
        "file": "year-wrapped-builder.png",
        "kicker": "FREE TOOL",
        "title": "Year Wrapped Prompt Builder",
        "sub": "Copy a recap prompt that uses only real evidence",
    },
    {
        "file": "session-handoff.png",
        "kicker": "FREE TOOL",
        "title": "Session Handoff Builder",
        "sub": "Turn one chat into a dated handoff note",
    },
    {
        "file": "skill-builder.png",
        "kicker": "FREE TOOL",
        "title": "Skill Card Builder",
        "sub": "Build a SKILL.md file and a plain prompt",
    },
    {
        "file": "bot-link-checker.png",
        "kicker": "FREE TOOL",
        "title": "Link Check for Bot Files",
        "sub": "Paste a bot file and review every link",
    },
    {
        "file": "ai-task-sorter.png",
        "kicker": "FREE TOOL",
        "title": "Which of my daily tasks can AI take",
        "sub": "Copy a prompt that sorts automate, assist, or keep",
    },
]


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def wrap(draw: ImageDraw.ImageDraw, text: str, face: ImageFont.FreeTypeFont, width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=face) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_logo(draw: ImageDraw.ImageDraw, x: int, y: int) -> None:
    draw.rounded_rectangle((x, y, x + 56, y + 56), radius=12, fill=NAVY2)
    draw.rectangle((x + 12, y + 32, x + 20, y + 44), fill=CREAM)
    draw.rectangle((x + 24, y + 22, x + 32, y + 44), fill=CREAM)
    draw.rectangle((x + 36, y + 12, x + 44, y + 44), fill=RED)


def render(card: dict[str, str]) -> None:
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, W, 118), fill=NAVY)
    draw.rectangle((0, 118, W, 126), fill=RED)
    draw.rectangle((0, H - 18, W, H), fill=NAVY)
    draw_logo(draw, 56, 32)
    kicker_font = font(FONT_MED, 22)
    brand_font = font(FONT_BOLD, 26)
    title_font = font(FONT_BOLD, 58)
    sub_font = font(FONT_MED, 30)
    foot_font = font(FONT_MED, 24)
    draw.text((128, 46), "@UltrAiHQ", font=brand_font, fill=WHITE)
    draw.text((56, 168), card["kicker"], font=kicker_font, fill=RED)
    y = 214
    for line in wrap(draw, card["title"], title_font, 1080):
        draw.text((56, y), line, font=title_font, fill=NAVY)
        y += 70
    y += 12
    for line in wrap(draw, card["sub"], sub_font, 1080):
        draw.text((56, y), line, font=sub_font, fill=MUTED)
        y += 40
    draw.text((56, 548), "ultraihq.github.io", font=foot_font, fill=INK)
    OUT.mkdir(parents=True, exist_ok=True)
    img.save(OUT / card["file"], "PNG", optimize=True)


def main() -> None:
    for card in CARDS:
        for key in ("kicker", "title", "sub"):
            if ":" in card[key] or "\u2014" in card[key]:
                raise SystemExit(f"{card['file']} {key} has a colon or em dash")
        render(card)
        print(card["file"])


if __name__ == "__main__":
    main()
