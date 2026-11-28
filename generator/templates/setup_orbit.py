"""SVG template: My Setup — tools as planets orbiting a core (850x320)."""

import math

from generator.templates.card_base import WIDTH, frame, star
from generator.utils import esc

HEIGHT = 320
CX, CY = WIDTH / 2, 180
ORBITS = [(170, 62), (300, 108)]  # (rx, ry), inner to outer


def _orbit_path(rx: float, ry: float) -> str:
    return (
        f"M {CX - rx} {CY} a {rx} {ry} 0 1 0 {2 * rx} 0 "
        f"a {rx} {ry} 0 1 0 {-2 * rx} 0"
    )


def _positions(count: int) -> list:
    """Spread planets by angle, alternating between the two orbits."""
    points = []
    for i in range(count):
        angle = math.radians(-90 + i * 360 / count)
        rx, ry = ORBITS[i % 2]
        points.append((CX + rx * math.cos(angle), CY + ry * math.sin(angle)))
    return points


def _core(color: str, theme: dict) -> str:
    """A ringed planet: back half of the ring, the globe, then the front half."""
    rx, ry = 36, 10
    back = f"M {CX - rx} {CY} a {rx} {ry} 0 0 1 {2 * rx} 0"
    front = f"M {CX + rx} {CY} a {rx} {ry} 0 0 1 {-2 * rx} 0"
    ring = f'fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round"'
    tilt = f'transform="rotate(-18 {CX} {CY})"'
    return f'''  <circle cx="{CX}" cy="{CY}" r="30" fill="{color}" opacity="0.1"><animate attributeName="r" values="26;36;26" dur="5s" repeatCount="indefinite"/></circle>
  <defs>
    <radialGradient id="planet-body" cx="0.35" cy="0.3" r="0.75">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="35%" stop-color="{color}"/>
      <stop offset="100%" stop-color="{theme['void']}"/>
    </radialGradient>
  </defs>
  <path d="{back}" {ring} opacity="0.5" {tilt}/>
  <circle cx="{CX}" cy="{CY}" r="19" fill="url(#planet-body)"/>
  <path d="{front}" {ring} {tilt}/>
  <g {tilt}><circle r="2" fill="#ffffff"><animateMotion dur="4s" repeatCount="indefinite" path="{back} a {rx} {ry} 0 0 1 {-2 * rx} 0"/></circle></g>'''


def render(arm: dict, color: str, theme: dict) -> str:
    """Render the setup card for one galaxy arm."""
    items = arm.get("items", [])
    parts = []

    for i, (rx, ry) in enumerate(ORBITS):
        path = _orbit_path(rx, ry)
        parts.append(
            f'  <path d="{path}" fill="none" stroke="{color}" stroke-width="0.8" '
            f'stroke-dasharray="3,5" opacity="0.35"/>'
        )
        parts.append(
            f'  <circle r="2" fill="{color}" opacity="0.8">'
            f'<animateMotion dur="{14 + i * 8}s" repeatCount="indefinite" path="{path}"/>'
            f'</circle>'
        )

    parts.append(_core(color, theme))

    for i, (item, (x, y)) in enumerate(zip(items, _positions(len(items)))):
        label_width = len(item) * 7.5 + 18
        parts.append(star(x, y, color, i * 0.5))
        parts.append(
            f'  <rect x="{x - label_width / 2:.1f}" y="{y + 13:.1f}" width="{label_width:.1f}" height="19" rx="9.5" '
            f'fill="{theme["void"]}" stroke="{color}" stroke-opacity="0.4"/>\n'
            f'  <text x="{x:.1f}" y="{y + 26:.1f}" fill="{theme["text_bright"]}" font-size="11" '
            f'font-family="monospace" text-anchor="middle">{esc(item)}</text>'
        )

    return frame("setup", "MY SETUP", arm.get("name", ""), HEIGHT, color, theme, "\n".join(parts))
