#!/usr/bin/env python3
"""Update streak and progress badges based on filled daily logs."""
from __future__ import annotations

from pathlib import Path
from typing import Iterable, List

BASE_DIR = Path(__file__).resolve().parent.parent
DAY_COUNT = 100
DAY_PREFIX = "day-"


def day_logged(readme: Path) -> bool:
    """Return True if the README has content entered under "What I did today"."""
    if not readme.exists():
        return False

    lines = readme.read_text(encoding="utf-8").splitlines()
    in_section = False
    for line in lines:
        stripped = line.strip()
        if stripped.lower().startswith("### what i did today"):
            in_section = True
            continue
        if in_section:
            if stripped.startswith("### "):
                break
            if stripped.startswith("- ") and len(stripped) > 2:
                return True
    return False


def collect_completed_days() -> List[int]:
    completed: List[int] = []
    for day in range(1, DAY_COUNT + 1):
        folder = BASE_DIR / f"{DAY_PREFIX}{day:02d}"
        readme = folder / "README.md"
        if day_logged(readme):
            completed.append(day)
    return completed


def compute_current_streak(days: Iterable[int]) -> int:
    streak = 0
    previous = 0
    for day in sorted(days):
        if previous and day == previous + 1:
            streak += 1
        else:
            streak = 1
        previous = day
    return streak if previous else 0


def choose_color(percent: float) -> str:
    if percent >= 1.0:
        return "#2cbe4e"
    if percent >= 0.75:
        return "#1f77d0"
    if percent >= 0.5:
        return "#f1c40f"
    if percent > 0:
        return "#fe7d37"
    return "#9f9f9f"


def badge_svg(label: str, message: str, color: str) -> str:
    padding = 10
    char_width = 6  # rough approximation for monospace badge text
    label_width = padding + char_width * len(label) + padding
    message_width = padding + char_width * len(message) + padding
    total_width = label_width + message_width

    return f"""<svg xmlns='http://www.w3.org/2000/svg' width='{total_width}' height='20' role='img' aria-label='{label}: {message}'>
  <title>{label}: {message}</title>
  <linearGradient id='smooth' x2='0' y2='100%'>
    <stop offset='0' stop-color='#fff' stop-opacity='.7'/>
    <stop offset='.1' stop-color='#eee' stop-opacity='.1'/>
    <stop offset='.9' stop-color='#000' stop-opacity='.3'/>
    <stop offset='1' stop-color='#000' stop-opacity='.5'/>
  </linearGradient>
  <mask id='round'>
    <rect width='{total_width}' height='20' rx='3' fill='#fff'/>
  </mask>
  <g mask='url(#round)'>
    <rect width='{label_width}' height='20' fill='#555'/>
    <rect x='{label_width}' width='{message_width}' height='20' fill='{color}'/>
    <rect width='{total_width}' height='20' fill='url(#smooth)'/>
  </g>
  <g fill='#fff' text-anchor='middle' font-family="DejaVu Sans,Verdana,Geneva,sans-serif" font-size='11'>
    <text x='{label_width / 2}' y='15' fill='#010101' fill-opacity='.3'>{label}</text>
    <text x='{label_width / 2}' y='14'>{label}</text>
    <text x='{label_width + message_width / 2}' y='15' fill='#010101' fill-opacity='.3'>{message}</text>
    <text x='{label_width + message_width / 2}' y='14'>{message}</text>
  </g>
</svg>
"""


def write_badge(path: Path, svg: str) -> None:
    path.write_text(svg, encoding="utf-8")


def main() -> None:
    completed_days = collect_completed_days()
    completed_total = len(completed_days)
    current_streak = compute_current_streak(completed_days)

    streak_color = choose_color(current_streak / DAY_COUNT if DAY_COUNT else 0)
    progress_percent = completed_total / DAY_COUNT if DAY_COUNT else 0
    progress_color = choose_color(progress_percent)

    streak_svg = badge_svg("streak", f"{current_streak} days", streak_color)
    progress_svg = badge_svg("progress", f"{int(progress_percent * 100)}%", progress_color)

    write_badge(BASE_DIR / "streak-badge.svg", streak_svg)
    write_badge(BASE_DIR / "progress-badge.svg", progress_svg)


if __name__ == "__main__":
    main()
