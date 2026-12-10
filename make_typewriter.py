"""Generate crisp light/dark animated typewriter SVGs for GitHub Profile README."""
from pathlib import Path

TEXT = "Ship systems that prove it."
CHAR_W = 19.2
START_X = 58.0
FONT_SIZE = 33
STEPS = len(TEXT)
REVEAL_END = 0.46


def build_svg(theme: str) -> str:
    is_dark = theme == "dark"
    prompt_color = "#38bdf8" if is_dark else "#0b6477"
    text_color = "#f1f5f9" if is_dark else "#0f1012"
    cursor_color = "#22c55e" if is_dark else "#18a05f"

    total_w = round(STEPS * CHAR_W, 1)
    widths = [round(i * CHAR_W, 1) for i in range(STEPS + 1)]
    key_times = [round((i / STEPS) * REVEAL_END, 4) for i in range(STEPS + 1)]
    widths_str = ";".join(str(w) for w in widths)
    times_str = ";".join(str(t) for t in key_times)
    cursor_x = round(START_X + total_w + 6, 1)
    view_w = int(cursor_x + 30)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {view_w} 96"
     width="{view_w}" height="96" role="img"
     aria-label="{TEXT}">
  <title>{TEXT}</title>
  <defs>
    <clipPath id="reveal-{theme}">
      <rect x="{START_X}" y="20" height="56" width="0">
        <animate attributeName="width" values="{widths_str}" keyTimes="{times_str}"
                 dur="5.6s" repeatCount="indefinite" calcMode="discrete" />
      </rect>
    </clipPath>
    <style>
      .mono {{
        font-family: ui-monospace, 'JetBrains Mono', 'SF Mono', Menlo, Consolas, monospace;
        font-size: {FONT_SIZE}px;
        font-weight: 700;
      }}
    </style>
  </defs>

  <text x="18" y="60" class="mono" fill="{prompt_color}">&gt;</text>
  <g clip-path="url(#reveal-{theme})">
    <text x="{START_X}" y="60" class="mono" fill="{text_color}"
          textLength="{total_w}" lengthAdjust="spacing">{TEXT}</text>
  </g>
  <rect x="{cursor_x}" y="30" width="13" height="38" fill="{cursor_color}">
    <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1"
             dur="1.05s" repeatCount="indefinite" />
  </rect>
</svg>
"""


def main() -> None:
    assets = Path(__file__).resolve().parent / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    for theme in ("light", "dark"):
        (assets / f"typewriter-{theme}.svg").write_text(build_svg(theme), encoding="utf-8")


if __name__ == "__main__":
    main()
