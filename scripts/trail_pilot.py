"""Exploratory AIA sample. Run from project root with python -I."""
import contextlib
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aia_level1 import load, connected_core, profile

EXCLUDE = {78809622: [(3967, 915)], 157692406: [(30, 1264)],
           194794212: [(166, 816), (83, 3705)]}


def candidates(image, raw, rec):
    assert image.shape == raw.shape == (4096, 4096)
    for y, x in zip(*np.where(raw >= 5000)):
        if min(x % 2048, y % 2048, 2047-x % 2048, 2047-y % 2048) < 75:
            continue
        if np.hypot(x-2047.5, y-2047.5) < 1850:
            continue
        if any(max(abs(x-i), abs(y-j)) <= 100 for i, j in EXCLUDE.get(rec, [])):
            continue
        cut = np.s_[y-75:y+76, x-75:x+76]
        patch = raw[cut]
        if not np.isfinite(patch).all() or not np.isfinite(image[cut]).all():
            continue
        if patch.argmax() != 75*151+75:
            continue
        bg = np.median(image[y-25:y+26, x-25:x+26])
        if bg > 100:
            continue
        try:
            core = connected_core(patch[50:101, 50:101]-bg, 100)
        except ValueError:
            continue
        if (patch >= 1000).sum() != (patch[50:101, 50:101][core] >= 1000).sum():
            continue
        yield x, y, bg, core.sum()


def main():
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow("record quadrant x y peak_dn bg_dn pixels above below inward left right adjusted".split())
    for rec in (78809615, 78809622, 78809629, 157692406, 194794212):
        with contextlib.redirect_stdout(sys.stderr):
            image, raw, _ = load("data/aia", rec)
        for x, y, bg, size in candidates(image, raw, rec):
            q = ("U" if y < 2048 else "L") + ("L" if x < 2048 else "R")
            means = np.array([profile(image, x+i, y).mean(axis=1) for i in (0, -50, 50)])
            target, left, right = (means[:, 1]-means[:, 0]) * (1 if y < 2048 else -1)
            values = [*means[0], target, left, right, target-(left+right)/2]
            out.writerow([rec, q, x, y, raw[y, x], bg, size, *np.round(values, 3)])


if __name__ == "__main__":
    main()
