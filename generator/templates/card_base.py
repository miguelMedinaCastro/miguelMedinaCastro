"""Shared frame for the section cards (background, starfield, title)."""

from generator.utils import deterministic_random, esc

WIDTH = 850


def starfield(seed: str, height: int, theme: dict, count: int = 40) -> str:
    """Build deterministic twinkling background stars."""
    xs = deterministic_random(f"{seed}-x", count, 12, WIDTH - 12)
    ys = deterministic_random(f"{seed}-y", count, 12, height - 12)
    rs = deterministic_random(f"{seed}-r", count, 0.4, 1.2)
    ds = deterministic_random(f"{seed}-d", count, 3.0, 8.0)
    return "\n".join(
        f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{theme["text_dim"]}" opacity="0.15">'
        f'<animate attributeName="opacity" values="0.1;0.5;0.1" dur="{d:.1f}s" repeatCount="indefinite"/>'
        f'</circle>'
        for x, y, r, d in zip(xs, ys, rs, ds)
    )


def frame(seed: str, title: str, subtitle: str, height: int, color: str, theme: dict, body: str) -> str:
    """Wrap a card body in the common background and header."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}">
  <defs>
    <radialGradient id="{seed}-nebula">
      <stop offset="0%" stop-color="{color}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{color}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="12" ry="12"
        fill="{theme['nebula']}" stroke="{theme['star_dust']}" stroke-width="1"/>
  <ellipse cx="{WIDTH / 2}" cy="{height / 2 + 15}" rx="360" ry="{height / 2 - 15}" fill="url(#{seed}-nebula)"/>
{starfield(seed, height, theme)}
  <text x="30" y="38" fill="{theme['text_faint']}" font-size="11" font-family="monospace" letter-spacing="3">{esc(title)}</text>
  <text x="{WIDTH - 30}" y="38" fill="{color}" font-size="10" font-family="monospace" text-anchor="end" opacity="0.8">{esc(subtitle)}</text>
{body}
</svg>'''


def star(x: float, y: float, color: str, delay: float = 0.0) -> str:
    """A glowing, pulsing star node."""
    return (
        f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{color}" opacity="0.15">'
        f'<animate attributeName="r" values="7;11;7" dur="4s" begin="{delay:.1f}s" repeatCount="indefinite"/>'
        f'</circle>\n'
        f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"/>\n'
        f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="1.5" fill="#ffffff"/>'
    )
