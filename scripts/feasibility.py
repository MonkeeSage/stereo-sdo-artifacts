"""Validate feasibility pairs and count candidates without reading out profiles."""
import csv
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

import numpy as np
from astropy.io import fits

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aia_level1 import load, connected_core
from trail_pilot import candidates

DATA = Path("data/aia/feasibility")
OUT = Path("images/level1")
LOSSES = "geometry invalid nonmaximum background boundary isolation".split()


def validate(row):
    rec = int(row["record"])
    assert rec not in (78809615, 78809622, 78809629, 157692406, 194794212)
    for segment in ("image", "spikes"):
        path = DATA / f"aia.lev1_euv_12s.{rec}.{row[segment]}"
        with fits.open(path, disable_image_compression=True) as hdus:
            hdus.verify("exception")
            h = hdus[1].header
            assert hdus[1].verify_checksum() == hdus[1].verify_datasum() == 1, path
            assert h["DRMS_ID"] == f"aia.lev1_euv_12s:{rec}:{segment}", path
            assert h["RECNUM"] == rec and h["QUALITY"] == 0
            assert h["WAVELNTH"] == int(row["wavelength_angstrom"])
            assert h["CAMERA"] == int(row["camera"])
            assert h["NSPIKES"] == int(row["nspikes"])
            assert h["EXPTIME"] > 0 and abs(h["EXPTIME"]-float(row["exptime_s"])) < 1e-6
            obs = datetime.fromisoformat(h["T_OBS"])
            ref = datetime.fromisoformat(row["t_obs_utc"].rstrip("Z"))
            assert abs((obs-ref).total_seconds()) <= .01
    image, raw, _ = load(DATA, rec)
    assert image.shape == (4096, 4096)
    return image, raw


def audit(image, raw, counts):
    rows, cols = np.where(raw >= 5000)
    counts["threshold_pixels"] = len(rows)
    for y, x in zip(rows, cols):
        if (min(x % 2048, y % 2048, 2047-x % 2048, 2047-y % 2048) < 75
                or np.hypot(x-2047.5, y-2047.5) < 1850):
            counts["geometry"] += 1
            counts["inside_radius" if np.hypot(x-2047.5, y-2047.5) < 1850 else "margin_only"] += 1
            continue
        cut = np.s_[y-75:y+76, x-75:x+76]
        patch = raw[cut]
        if not np.isfinite(patch).all() or not np.isfinite(image[cut]).all():
            counts["invalid"] += 1
            continue
        if patch.argmax() != 75*151+75:
            counts["nonmaximum"] += 1
            continue
        counts["windows"] += 1
        bg = np.median(image[y-25:y+26, x-25:x+26])
        if bg > 100:
            counts["background"] += 1
            continue
        try:
            core = connected_core(patch[50:101, 50:101]-bg, 100)
        except ValueError:
            counts["boundary"] += 1
            continue
        outside = np.ones(patch.shape, bool)
        outside[50:101, 50:101] = ~core
        other = patch[outside].max()
        if other >= 1000:
            counts["isolation"] += 1
        if other < 2000:
            yield x, y, bg, core.sum(), other


def write(name, fields, rows):
    with (OUT / f"feasibility_{name}.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(fields)
        writer.writerows(rows)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    with open("feasibility_metadata.csv") as f:
        records = list(csv.DictReader(f))
    assert len(records) == len({r["record"] for r in records}) == 12
    fields = ["threshold_pixels", *LOSSES[:3], "windows", *LOSSES[3:], "primary", "secondary", "inside_radius", "margin_only"]
    results, events = [], []
    for row in records:
        rec = int(row["record"])
        image, raw = validate(row)
        counts = Counter()
        found = list(audit(image, raw, counts))
        primary = [item[:4] for item in found if item[-1] < 1000]
        assert primary == list(candidates(image, raw, rec))
        counts.update(primary=len(primary), secondary=len(found))
        assert counts["threshold_pixels"] == sum(counts[k] for k in LOSSES) + len(primary)
        results.append([rec, *(counts[k] for k in fields)])
        for x, y, bg, size, other in found:
            q = ("U" if y < 2048 else "L") + ("L" if x < 2048 else "R")
            events.append([rec, q, x, y, raw[y,x], bg, size, other, int(other < 1000)])
        del image, raw
    write("counts", ["record", *fields], results)
    write("cores", "record quadrant x y peak_dn bg_dn pixels outside_max_dn primary".split(), events)
    selected = [e for e in events if e[-1]]
    print(dict(zip(fields, np.sum([r[1:] for r in results], axis=0).tolist())))
    print("Primary by quadrant and size", Counter((e[1], int(e[6])) for e in selected))
    passed = (len(results) >= 9 and {e[1][0] for e in selected} == {"U", "L"}
              and any(e[6] >= 25 for e in selected))
    print("PASS" if passed else "PAUSE")


if __name__ == "__main__":
    main()
