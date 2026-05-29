# ASCII Art Studio

Turn any photo into ASCII art. Two ways to use it:

- **🌐 Web app** — open [`index.html`](index.html) in any browser. Drag in a photo, tune it live, download the result. No install, no server, and **your photo never leaves your computer** — all processing happens in the browser.
- **⌨️ CLI** — [`ascii_art.py`](ascii_art.py), a zero-dependency-ish Python script for the terminal.

> 🔴 **Live app:** once GitHub Pages is enabled, this runs at
> `https://harinar2000.github.io/ascii-art-studio/`

## Web app

Just open `index.html` (or visit the live link above). Features:

- Drag-and-drop, click-to-browse, or **paste (⌘V)** an image
- Live controls: detail/width, character style (Fine / Bold / Blocks), color, invert, dark/light background
- Export as **plain text**, **PNG**, or a standalone **HTML** page — or copy to clipboard

## CLI

Requires Python 3 and [Pillow](https://pypi.org/project/Pillow/) (`pip install Pillow`).

```bash
python3 ascii_art.py photo.jpg                 # mono, fits your terminal
python3 ascii_art.py photo.jpg --color          # full color (truecolor)
python3 ascii_art.py photo.jpg --width 120       # more detail
python3 ascii_art.py photo.jpg --invert          # for light backgrounds
python3 ascii_art.py photo.jpg --save out.txt    # save plain text
python3 ascii_art.py photo.jpg --html out.html   # export a colored web page
```

| Flag | Effect |
|------|--------|
| `--color` | colorize each character with the pixel's real color |
| `--width N` | output width in characters (default: terminal width) |
| `--invert` | swap dark/light (for light terminals or printing) |
| `--chars simple` | coarser character ramp |
| `--save FILE` | write art to a file |
| `--html FILE` | export a self-contained colored HTML page |

## Tips

High-contrast subjects — faces, logos, silhouettes — convert best. Busy, low-contrast
images tend to turn to mush.

---

🤖 Built with [Claude Code](https://claude.com/claude-code)
