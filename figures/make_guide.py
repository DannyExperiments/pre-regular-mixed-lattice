"""Render the shared worked example as a GIF and a standalone HTML guide."""

import json
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent

STAGES = [{'heading': 'Start with two cone points',
  'left': ['x = (1, 1, 0)', 'b + c = 1'],
  'right': ['y = (1, 0, 1)', 'b + c = 1'],
  'note': 'In the a = 1 section, both points lie on the boundary b + c = 1.'},
 {'heading': 'Translate the constraints',
  'left': ['w = x − y', 'w = (0, 1, −1)'],
  'right': ['Find P(w) in C', 'P(w) ≥ w lexicographically'],
  'note': 'Writing z = x − u turns the mixed lower-envelope problem into minimization over u in the '
          'cone.'},
 {'heading': 'Take the least feasible point',
  'left': ['first coordinate: 0', 'second coordinate: 1'],
  'right': ['third coordinate: 0', 'P(w) = (0, 1, 0)'],
  'note': 'Once the first two coordinates are fixed, the last coordinate must be at least max(−1, 0, '
          '−1) = 0.'},
 {'heading': 'Return to the lower envelope',
  'left': ['x − P(w) = (1, 0, 0)', 'a = 1'],
  'right': ['b + c = 0', '0 < 1'],
  'note': 'The lower envelope is outside the specific cone, so the space fails quasi-regularity.'}]


def font(size, bold=False):
    if bold:
        default = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        path = os.environ.get("TW_GUIDE_BOLD", default)
    else:
        default = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
        path = os.environ.get("TW_GUIDE_REGULAR", default)
    return ImageFont.truetype(path, size)


def draw(stage, index):
    image = Image.new("RGB", (1080, 584), "#101928")
    canvas = ImageDraw.Draw(image)
    canvas.text((55, 40), "MIXED LATTICE ENVELOPES", fill="#81ddca", font=font(19, True))
    canvas.text((55, 88), stage["heading"], fill="#f7f9ff", font=font(46, True))
    for x, column in ((55, "left"), (555, "right")):
        canvas.rounded_rectangle((x, 178, x + 470, 405), radius=22, fill="#1e2b41")
        for row, line in enumerate(stage[column]):
            canvas.text((x + 25, 211 + 57 * row), line, fill="#f7f9ff", font=font(29))
    note = stage["note"]
    words = note.split()
    lines = [""]
    for word in words:
        candidate = (lines[-1] + " " + word).strip()
        if canvas.textlength(candidate, font=font(25)) > 968:
            lines.append(word)
        else:
            lines[-1] = candidate
    canvas.multiline_text((55, 443), "\n".join(lines), fill="#b8c9dc", font=font(25), spacing=6)
    for step in range(len(STAGES)):
        x = 56 + 37 * step
        canvas.rounded_rectangle((x, 548, x + 24, 556), radius=4,
                                 fill="#81ddca" if step == index else "#3f536d")
    return image


def main():
    frames = [draw(stage, index) for index, stage in enumerate(STAGES)]
    frames[0].save(HERE / "guide.gif", save_all=True, append_images=frames[1:],
                   duration=[2600, 3000, 3200, 3600], loop=0, optimize=False)
    template = (HERE / "viewer-template.html").read_text()
    output = template.replace("__STAGES_JSON__", json.dumps(STAGES, ensure_ascii=False))
    (HERE / "explore.html").write_text(output)


if __name__ == "__main__":
    main()
