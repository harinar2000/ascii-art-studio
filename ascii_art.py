#!/usr/bin/env python3
"""
ascii_art — turn any photo into terminal art.

Examples:
    python3 ascii_art.py photo.jpg                 # mono, fits your terminal
    python3 ascii_art.py photo.jpg --color         # full-color (truecolor)
    python3 ascii_art.py photo.jpg --width 120      # wider / more detail
    python3 ascii_art.py logo.png --invert          # for light backgrounds
    python3 ascii_art.py photo.jpg --save out.txt   # save mono to a text file
    python3 ascii_art.py photo.jpg --color --save out.ansi   # save colored

Flags:
    --color           color each character with the pixel's real color
    --width  N        output width in characters (default: terminal width)
    --invert          swap dark<->light (use for light terminals / printing)
    --chars  simple   use a coarser ramp (default: detailed)
    --save   FILE     also write the art to FILE (.txt mono, .ansi for color)
    --no-print        don't print to terminal (useful with --save)
"""

import sys
import shutil
import argparse

try:
    from PIL import Image
except ImportError:
    sys.exit("This needs Pillow:  python3 -m pip install Pillow")

RESET = "\033[0m"

# Dark -> bright. A space reads as "dark", '@' as "bright/dense" on a dark term.
RAMP_DETAILED = " .'`^\",:;Il!i~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
RAMP_SIMPLE   = " .:-=+*#%@"


def parse_args():
    p = argparse.ArgumentParser(add_help=True, description="Photo -> terminal ASCII art")
    p.add_argument("image", help="path to an image (jpg, png, gif, bmp, ...)")
    p.add_argument("--color", action="store_true", help="colorize using pixel colors")
    p.add_argument("--width", type=int, default=0, help="output width in chars")
    p.add_argument("--invert", action="store_true", help="swap dark/light")
    p.add_argument("--chars", choices=["detailed", "simple"], default="detailed")
    p.add_argument("--save", metavar="FILE", default="", help="write art to FILE")
    p.add_argument("--html", metavar="FILE", default="", help="export colored art as an HTML page")
    p.add_argument("--no-print", action="store_true", help="skip terminal output")
    return p.parse_args()


def load_image(path):
    try:
        return Image.open(path).convert("RGB")
    except FileNotFoundError:
        sys.exit(f"No such image: {path}")
    except Exception as e:
        sys.exit(f"Couldn't open image: {e}")


def target_width(requested):
    if requested > 0:
        return requested
    try:
        return max(20, min(shutil.get_terminal_size().columns, 100))
    except Exception:
        return 80


def resize(img, width):
    # Terminal cells are ~2x taller than wide, so halve the row count.
    w0, h0 = img.size
    ratio = h0 / w0
    height = max(1, int(width * ratio * 0.5))
    return img.resize((width, height))


def render(img, ramp, color, invert):
    px = img.load()
    w, h = img.size
    n = len(ramp)
    out_lines = []
    for y in range(h):
        line = []
        for x in range(w):
            r, g, b = px[x, y]
            # perceptual luminance 0..255
            lum = (0.299 * r + 0.587 * g + 0.114 * b)
            t = lum / 255.0
            if invert:
                t = 1.0 - t
            ch = ramp[min(n - 1, int(t * n))]
            if color:
                line.append(f"\033[38;2;{r};{g};{b}m{ch}")
            else:
                line.append(ch)
        out_lines.append("".join(line) + (RESET if color else ""))
    return "\n".join(out_lines)


def render_html(img, ramp, invert, title="ascii-art"):
    """Self-contained HTML page with colored, monospace ASCII art."""
    px = img.load()
    w, h = img.size
    n = len(ramp)
    esc = {"&": "&amp;", "<": "&lt;", ">": "&gt;", " ": "&nbsp;"}
    rows = []
    for y in range(h):
        cells = []
        for x in range(w):
            r, g, b = px[x, y]
            t = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
            if invert:
                t = 1.0 - t
            ch = ramp[min(n - 1, int(t * n))]
            ch = esc.get(ch, ch)
            cells.append(f'<span style="color:#{r:02x}{g:02x}{b:02x}">{ch}</span>')
        rows.append("".join(cells))
    body = "\n".join(rows)
    return (
        "<!doctype html><html><head><meta charset='utf-8'>"
        f"<title>{title}</title></head>"
        "<body style='background:#0a0e1a;margin:0;padding:24px'>"
        "<pre style='font-family:\"SF Mono\",Menlo,Consolas,monospace;"
        "font-size:8px;line-height:8px;letter-spacing:0;white-space:pre'>"
        f"{body}</pre></body></html>"
    )


def main():
    a = parse_args()
    ramp = RAMP_SIMPLE if a.chars == "simple" else RAMP_DETAILED
    img = load_image(a.image)
    img = resize(img, target_width(a.width))
    art = render(img, ramp, a.color, a.invert)

    if not a.no_print:
        print(art)

    if a.save:
        with open(a.save, "w", encoding="utf-8") as f:
            f.write(art + "\n")
        where = "(colored ANSI)" if a.color else "(plain text)"
        # printed to stderr so it doesn't pollute a redirected stdout
        print(f"\nSaved {where} -> {a.save}", file=sys.stderr)

    if a.html:
        html = render_html(img, ramp, a.invert)
        with open(a.html, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"\nSaved HTML page -> {a.html}  (open it in a browser)", file=sys.stderr)


if __name__ == "__main__":
    main()
