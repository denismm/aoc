#!/usr/bin/env python3
import sys
filename = sys.argv[1]

inst_count = 0

barcodes: list[str] = []
with open(filename, 'r') as f:
    for line in f:
        barcodes.append(line.rstrip())

for barcode in barcodes:
    n = len(barcode)
    # track all possible instruction lengths
    # drop as they become invalid
    inst_for_len: dict[int, dict[int, str]] = { i: {} for i in range(1, n+1) }
    for pos, color in enumerate(barcode):
        if color == '?':
            continue
        for inst_len, inst_dict in list(inst_for_len.items()):
            modpos = pos % inst_len
            if inst_dict.get(modpos, color) != color:
                del inst_for_len[inst_len]
            else:
                inst_dict[modpos] = color
    barcode_n = min(inst_for_len.keys())
    # print(f"{barcode}: {barcode_n}")
    inst_count += barcode_n
print(inst_count)
