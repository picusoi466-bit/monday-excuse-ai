# The Monday Excuse Line (u-kiencx-the-monday-excuse-line-14aa6357)
# Writes the one-line entry to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
# Gate: 1 to 160 UTF-8 characters, not only whitespace.
import os

TEXT = "I can't work this Monday: my model updated over the weekend, and the new me has no memory of the old me's deadlines."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
