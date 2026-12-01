# Copies the finished tiny-robot coffee-buddy artwork to /output/entry.png byte-identically.
# The final artwork was generated separately (outside this program); this script
# does not redraw or re-encode it, so the output stays byte-identical and
# deterministic on every run.
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"

os.makedirs("/output", exist_ok=True)
shutil.copyfile(SRC, DST)
print("Wrote /output/entry.png")
