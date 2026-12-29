"""Reconstruct AIA events, measure cores and residual trails, and render panels.

Usage: .venv/bin/python -I scripts/aia_level1.py data/aia images/level1
All reported positions are zero-based, top-down. FITS indices are bottom-up.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from astropy.io import fits
from PIL import Image

# ID, JSOC record, approximate browse position, panel size
ARTIFACTS = [
    ("A2", 78809622, (3964, 910), 600),
    ("A3", 157692406, (32, 1265), 100),
    ("A4a", 194794212, (148, 778), 150),
    ("A4b", 194794212, (58, 3665), 100),
]
A2_NEIGHBOURS = [78809615, 78809629]


def restore(img, spikes):
    idx, original, replacement = spikes
    idx = idx.astype(np.int64)
    if (np.any(idx < 0) or np.any(idx >= img.size)
            or np.unique(idx).size != idx.size
            or not np.array_equal(img.flat[idx], replacement)):
        raise ValueError("Invalid spike indices or Level-1 replacement mismatch")
    restored = img.copy()
    restored.flat[idx] = original
    mask = np.zeros(img.shape, bool)
    mask.flat[idx] = True
    return restored, mask


def load(data, rec):
    stem = f"{data}/aia.lev1_euv_12s.{rec}"
    with fits.open(f"{stem}.image_lev1.fits") as h:
        img, hdr = h[1].data.astype(float), h[1].header
    spikes = fits.getdata(f"{stem}.spikes.fits", 1)
    if spikes.shape != (3, hdr["NSPIKES"]):
        raise ValueError(f"Unexpected spike count for {rec}")
    restored, mask = restore(img, spikes)
    print(rec, hdr["T_OBS"], hdr["WAVELNTH"], "Å", hdr["EXPTIME"], "s",
          hdr["NSPIKES"], "replacements verified; Level-1 max", img.max())
    return img[::-1], restored[::-1], mask[::-1]


def head(img, x, y):
    left = max(0, x - 60)
    win = img[y - 60:y + 60, left:x + 60]
    dy, dx = np.unravel_index(np.argmax(win), win.shape)
    return left + dx, y - 60 + dy


def connected_core(excess, threshold):
    """Eight-connected component containing the central pixel of a 51² cut."""
    eligible = excess > threshold
    if not eligible[25, 25]:
        raise ValueError("Peak below core threshold")
    core = np.zeros_like(eligible)
    stack = [(25, 25)]
    while stack:
        y, x = stack.pop()
        if core[y, x]:
            continue
        if x in (0, 50) or y in (0, 50):
            raise ValueError("Core reaches window boundary; inspect selection")
        core[y, x] = True
        stack.extend((j, i) for j in range(y - 1, y + 2)
                     for i in range(x - 1, x + 2) if eligible[j, i])
    return core


def profile(img, x, y):
    """Signed peak-column excess against symmetric, same-row controls."""
    rows = y + np.array([-1, 1])[:, None] * np.arange(26, 76)
    offsets = np.arange(10, 21)
    cols = x + np.concatenate((-offsets, offsets))
    background = np.median(img[rows[..., None], cols], axis=-1)
    return img[rows, x] - background


def measure(name, lev1, restored, mask, x, y, summary, pixels, profiles):
    box = np.s_[y - 25:y + 26, x - 25:x + 26]
    bg = np.median(lev1[box])
    before, after = restored[box] - bg, lev1[box] - bg
    up, down = profile(lev1, x, y)
    for distance, a, b in zip(range(26, 76), up, down):
        profiles.writerow([name, distance, a, b])
    for threshold in (50, 100, 200):
        core = connected_core(before, threshold)
        removed = 100 * (1 - after[core].clip(min=0).sum() / before[core].sum())
        summary.writerow([name, x, y, int(restored[y, x]), int(lev1[y, x]), bg,
                          threshold, core.sum(), mask[box][core].sum(),
                          f"{removed:.2f}", f"{up.mean():.2f}", f"{down.mean():.2f}"])
        if threshold == 100:
            for j, i in np.argwhere(core):
                row, col = y + j - 25, x + i - 25
                pixels.writerow([name, col, row, int(restored[row, col]),
                                 int(lev1[row, col]), int(mask[row, col])])


def figure(path, lev1, restored, x, y, size):
    x0 = min(max(0, x - size // 2), 4096 - size)
    y0 = min(max(0, y - size // 4), 4096 - size)
    box = np.s_[y0:y0 + size, x0:x0 + size]
    lo = np.median(lev1[box]) - 5
    hi = restored[y, x]
    fig = Image.new("L", (1210, 600), 255)
    for offset, img in [(0, lev1), (610, restored)]:
        v = np.log10(np.clip(img[box] - lo, 1, None)) / np.log10(hi - lo)
        panel = Image.fromarray((np.clip(v, 0, 1) * 255).astype(np.uint8))
        fig.paste(panel.resize((600, 600), Image.Resampling.NEAREST), (offset, 0))
    fig.save(path)


def main(data, outdir):
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    with ((out / "measurements.csv").open("w", newline="") as f,
          (out / "core_pixels.csv").open("w", newline="") as g,
          (out / "profiles.csv").open("w", newline="") as h):
        summary, pixels, profiles = [csv.writer(file, lineterminator="\n")
                                     for file in (f, g, h)]
        summary.writerow("id x y restored_peak_dn same_pixel_level1_dn bg_dn "
                         "threshold_dn core_pixels flagged removed_pct "
                         "level1_above_dn level1_below_dn".split())
        pixels.writerow("id x y restored_dn level1_dn flagged".split())
        profiles.writerow("id distance_px level1_above_dn level1_below_dn".split())
        for name, rec, pos, size in ARTIFACTS:
            lev1, restored, mask = load(data, rec)
            x, y = head(restored, *pos)
            measure(name, lev1, restored, mask, x, y, summary, pixels, profiles)
            figure(out / f"{name}_level1_vs_respiked.png", lev1, restored, x, y, size)
            if name == "A2":
                for neighbour in A2_NEIGHBOURS:
                    _, other, _ = load(data, neighbour)
                    print("Restored 40×40 maximum:", other[y-20:y+20, x-20:x+20].max())


if __name__ == "__main__":
    main(*sys.argv[1:3])
