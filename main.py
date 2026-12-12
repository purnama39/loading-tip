#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life (make.fun entry)."""
import os

LINE = ("Tip: reply 'just checking in' to add one business day, "
        "or start now — the deadline already knows where you live.")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
