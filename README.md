# TIFF — Academic figure studio

## Murray Bowen — complete F01–F30

30 main figures for 30 slides, plus two standalone chart panels (F22A and F22B). The cumulative Word document uses the 30 main PNG previews, on pages 3–32. Textbook images and the private document are not published in this repository.

| Round | Figures | Reproducible generator |
|---|---|---|
| 1 | F01–F07 | [render_round1.py](murray-bowen/round1/render_round1.py) |
| 2 | F08–F13 (corrected) | [render_round2.py](murray-bowen/round2/render_round2.py) |
| 3 | F14–F18 | [render_round3.py](murray-bowen/round3/render_round3.py) |
| 4 | F19–F22, F22A/B | [render_round4.py](murray-bowen/round4/render_round4.py) |
| 5 | F23–F30 | [render_round5.py](murray-bowen/round5/render_round5.py) |

Install dependencies using `python -m pip install pillow cairosvg` (Python 3.12+; working Cairo installation required). Run each generator from the repository checkout, e.g. `python murray-bowen/round2/render_round2.py`. Each creates SVG, PNG previews, TIFF and a figure manifest in its own directory.

TIFF: 4800 × 2700 px, RGB, 600 DPI, lossless LZW. Font stack: Times New Roman, Tinos, Liberation Serif, serif; exact rendering depends on installed fonts. The original diagram generator files were checked against their local Git blob hashes. No textbook scans or private course document are included.
