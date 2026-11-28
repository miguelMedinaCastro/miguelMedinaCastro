"""SVG template: Deep Space — low-level topics along one constellation (850x210)."""

from generator.templates.card_base import WIDTH, frame, star
from generator.utils import esc

HEIGHT = 210
WAVE = [118, 82, 140, 94, 128]
MARGIN = 80


def render(arm: dict, color: str, theme: dict) -> str:
    """Render the deep space card for one galaxy arm."""
    items = arm.get("items", [])
    step = (WIDTH - 2 * MARGIN) / max(len(items) - 1, 1)
    points = [
        (MARGIN + i * step if len(items) > 1 else WIDTH / 2, WAVE[i % len(WAVE)])
        for i in range(len(items))
    ]
    parts = []

    if len(points) > 1:
        path = "M " + " L ".join(f"{x:.1f} {y}" for x, y in points)
        parts.append(
            f'  <path d="{path}" fill="none" stroke="{color}" stroke-width="1" opacity="0.4"/>'
        )
        # Comet travelling along the constellation
        parts.append(
            f'  <circle r="2.5" fill="#ffffff">'
            f'<animateMotion dur="9s" repeatCount="indefinite" path="{path}"/></circle>'
        )

    for i, (item, (x, y)) in enumerate(zip(items, points)):
        parts.append(star(x, y, color, i * 0.6))
        parts.append(
            f'  <text x="{x:.1f}" y="{y + 30}" fill="{theme["text_bright"]}" font-size="12" '
            f'font-family="monospace" text-anchor="middle">{esc(item)}</text>'
        )

    # Decorative bit stream
    parts.append(
        f'  <text x="{WIDTH / 2}" y="{HEIGHT - 16}" fill="{color}" font-size="9" font-family="monospace" '
        f'text-anchor="middle" letter-spacing="4" opacity="0.3">01001011 01000101 01010010 01001110 01000101 01001100</text>'
    )

    return frame("deep", "DEEP SPACE", arm.get("name", ""), HEIGHT, color, theme, "\n".join(parts))
