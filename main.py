# Copies the finished tiny-robot coffee-buddy artwork to /output/entry.png byte-identically.
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"

os.makedirs("/output", exist_ok=True)
shutil.copyfile(SRC, DST)
print("Wrote /output/entry.png")
