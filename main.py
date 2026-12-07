#!/usr/bin/env python3
import os
# v2 punch: 'chaos in a soup bowl' paints her in one stroke, lands in five seconds
# v3 tweak: keep honest short form, vet quote carries specific cat not generic
LINE = 'Miso, because the vet said she was chaos in a soup bowl and the name stuck before I could say no.'
assert 1 <= len(LINE) <= 280 and "\n" not in LINE and LINE.strip()
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(LINE + "\n")
print(LINE)
