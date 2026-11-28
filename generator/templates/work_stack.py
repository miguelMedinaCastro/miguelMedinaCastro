"""SVG template: Work Stack — one constellation per category (dynamic height)."""

from generator.templates.card_base import WIDTH, frame, star
from generator.utils import esc

ROW_HEIGHT = 44
FIRST_ROW = 112
ZIGZAG = [0, 18]
LABEL_OFFSET = 42  # label x, relative to the leftmost star
BLOCK_WIDTH = 150  # stars plus labels, used to center each column


def group_items(arm: dict) -> list:
    """Return (category, items) pairs.

    `items` is the source of truth; the optional `groups` mapping only
    categorizes them. Items left out of every group fall under "Other".
    """
    items = arm.get("items", [])
    grouped = []
    used = set()
    for label, members in (arm.get("groups") or {}).items():
        selected = [m for m in members if m in items and m not in used]
        if selected:
            grouped.append((label, selected))
            used.update(selected)
    rest = [i for i in items if i not in used]
    if rest:
        grouped.append(("Other" if grouped else arm.get("name", ""), rest))
    return grouped


def render(arm: dict, color: str, theme: dict) -> str:
    """Render the work stack card for one galaxy arm."""
    groups = group_items(arm)
    longest = max((len(members) for _, members in groups), default=1)
    height = FIRST_ROW + (longest - 1) * ROW_HEIGHT + 45
    column = (WIDTH - 40) / max(len(groups), 1)
    parts = []

    for col, (label, members) in enumerate(groups):
        left = 20 + col * column
        base_x = left + (column - BLOCK_WIDTH) / 2
        points = [
            (base_x + ZIGZAG[row % len(ZIGZAG)], FIRST_ROW + row * ROW_HEIGHT)
            for row in range(len(members))
        ]
        if col:
            parts.append(
                f'  <line x1="{left:.1f}" y1="60" x2="{left:.1f}" y2="{height - 25}" '
                f'stroke="{theme["star_dust"]}" stroke-width="1"/>'
            )
        parts.append(
            f'  <text x="{left + column / 2:.1f}" y="74" fill="{color}" font-size="12" '
            f'font-family="monospace" text-anchor="middle">{esc(label)}</text>'
        )
        if len(points) > 1:
            line = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
            parts.append(
                f'  <polyline points="{line}" fill="none" stroke="{color}" stroke-width="1" '
                f'stroke-dasharray="5,4" opacity="0.5">'
                f'<animate attributeName="stroke-dashoffset" from="18" to="0" dur="2s" repeatCount="indefinite"/>'
                f'</polyline>'
            )
        for row, (item, (x, y)) in enumerate(zip(members, points)):
            parts.append(star(x, y, color, (col + row) * 0.4))
            parts.append(
                f'  <text x="{base_x + LABEL_OFFSET:.1f}" y="{y + 4:.1f}" fill="{theme["text_bright"]}" '
                f'font-size="13" font-family="sans-serif">{esc(item)}</text>'
            )

    return frame("work", "WORK STACK", arm.get("name", ""), height, color, theme, "\n".join(parts))
