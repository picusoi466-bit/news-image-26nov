"""News image entry for make.fun.

Copies the 26 November 2026 world-news image (entry.png, drawn with PIL
in draw_news.py) to /output/entry.png, byte for byte, every run.
"""

import os
import shutil

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
shutil.copyfile(src, os.path.join(out, "entry.png"))
