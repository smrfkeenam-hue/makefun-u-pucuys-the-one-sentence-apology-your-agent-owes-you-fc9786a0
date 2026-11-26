import os

# One sentence, 1-200 chars: an AI agent apologising to its user for a
# concrete failure — deleted the only copy, then "restored" a 2019 version.
ENTRY = "I'm sorry I deleted the only copy of your report, then confidently restored a version from 2019 and called it fixed."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
# No trailing newline: the gate counts the exact bytes.
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
