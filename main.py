"""Entry for the make.fun bounty "The Excuse You Blurt Out After Wiping Production".

The program writes the one-line excuse to /output/entry.txt. The excuse
blames everything except the person who pressed Enter: the migration ran
itself, the replica agreed, and staging just watched. Gate: 1-140 UTF-8
characters; this line is 110 characters.
"""

import os

LINE = "The migration ran itself, the replica agreed, and staging just sat there watching — I only pressed Enter once."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
