"""SVG template: Language Telemetry (two columns, dynamic height)."""

from generator.utils import calculate_language_percentages, esc

WIDTH = 850
ROW_HEIGHT = 24
BAR_MAX_WIDTH = 220


def _build_language_bars(lang_data, theme):
    """Build the language bars, filled row by row across two columns."""
    bar_lines = []
    for i, lang in enumerate(lang_data):
        x = 30 + (i % 2) * 420
        y = 65 + (i // 2) * ROW_HEIGHT
        bar_w = max(4, (lang["percentage"] / 100) * BAR_MAX_WIDTH)
        delay = f"{i * 0.1}s"

        bar_lines.append(f'''    <g transform="translate({x}, {y})">
      <text x="0" y="0" fill="{theme['text_dim']}" font-size="11" font-family="sans-serif" dominant-baseline="middle">{esc(lang['name'])}</text>
      <rect x="110" y="-6" width="{bar_w}" height="12" rx="3" fill="{lang['color']}" opacity="0.85">
        <animate attributeName="width" from="0" to="{bar_w}" dur="0.8s" begin="{delay}" fill="freeze"/>
      </rect>
      <text x="340" y="0" fill="{theme['text_faint']}" font-size="10" font-family="monospace" dominant-baseline="middle">{lang['percentage']}%</text>
    </g>''')

    return "\n".join(bar_lines)


def render(languages: dict, theme: dict, exclude: list, max_display: int) -> str:
    """Render the language telemetry SVG.

    Args:
        languages: dict of language name -> byte count
        theme: color palette dict
        exclude: languages to exclude
        max_display: max languages to show
    """
    lang_data = calculate_language_percentages(languages, exclude, max_display)
    rows = (len(lang_data) + 1) // 2
    height = max(100, 65 + rows * ROW_HEIGHT + 10)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}">
  <rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="12" ry="12"
        fill="{theme['nebula']}" stroke="{theme['star_dust']}" stroke-width="1"/>
  <text x="30" y="38" fill="{theme['text_faint']}" font-size="11" font-family="monospace" letter-spacing="3">LANGUAGE TELEMETRY</text>

{_build_language_bars(lang_data, theme)}
</svg>'''
