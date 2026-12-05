#!/usr/bin/env python3
import sys
filename = sys.argv[1]

inst_count = 0

barcodes: list[str] = []
with open(filename, 'r') as f:
    for line in f:
        barcodes.append(line.rstrip())

barcode = "".join(barcodes)
n = len(barcode)
# all-at-once is too slow
# so do len by len, stopping when we get a failure

class InvalidLength(Exception):
    pass

for inst_len in range(1, n + 1):
    try:
        inst_dict: dict[int, str] = {}
        for pos, color in enumerate(barcode):
            if color == '?':
                continue
            modpos = pos % inst_len
            if inst_dict.get(modpos, color) != color:
                raise InvalidLength(inst_len)
            else:
                inst_dict[modpos] = color
        # made it through
        print(inst_len)
        exit(0)
    except InvalidLength:
        continue
