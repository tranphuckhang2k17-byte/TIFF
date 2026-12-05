"""Render the reproducible F01 SVG. No generative image assets."""
from pathlib import Path
from PIL import Image, ImageCms
import cairosvg
import io
import csv
import subprocess

ROOT = Path(__file__).resolve().parent
SVG = ROOT / "svg" / "F01.svg"
for folder in ("preview", "tiff"):
    (ROOT / folder).mkdir(exist_ok=True)
try:
    font = subprocess.check_output(["fc-match", "-f", "%{family}", "Times New Roman"], text=True).strip()
except (OSError, subprocess.CalledProcessError):
    font = "Unverified (check installed Times New Roman)"
if font != "Times New Roman":
    print("Font verification:", font, "- use actual Times New Roman for final typesetting.")
W, H = 3544, 1772
png = cairosvg.svg2png(url=str(SVG), output_width=W, output_height=H)
im = Image.open(io.BytesIO(png)).convert("RGB")
icc = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
im.save(ROOT / "tiff" / "F01.tiff", compression="tiff_lzw", dpi=(600, 600), icc_profile=icc)
im.save(ROOT / "preview" / "F01.png", dpi=(600, 600), icc_profile=icc)
with Image.open(ROOT / "tiff" / "F01.tiff") as check:
    assert check.size == (W,H) and check.mode == "RGB"
    assert all(abs(d-600) < 0.1 for d in check.info["dpi"])
    assert check.info["compression"] == "tiff_lzw"
with (ROOT / "figure-manifest.csv").open("w", encoding="utf-8-sig", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["figure", "width_px", "height_px", "dpi", "color", "compression", "font_detected"])
    writer.writerow(["F01", W, H, 600, "sRGB", "LZW", font])
print("Rendered F01:", W, H, "600 DPI; font:", font)
