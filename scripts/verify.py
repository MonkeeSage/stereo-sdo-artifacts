"""Offline regression checks. Run from the repository root without -O."""
import csv
from pathlib import Path
import runpy
import shutil
import subprocess
import tempfile

import numpy as np
from PIL import Image, ImageChops


def check_methods(aia):
    excess = np.zeros((51, 51))
    excess[25, 25] = excess[26, 26] = excess[10, 10] = 101
    excess[25, 26] = 100
    core = aia["connected_core"](excess, 100)
    assert core.sum() == 2 and core[26, 26] and not core[10, 10]
    img = np.zeros((151, 51))
    img[50:101, 25] = 10000
    img[101:, 26] = 1000
    img[101:, 25] = 3
    img[:50, 25] = -1
    above, below = aia["profile"](img, 25, 75)
    assert np.all(above == -1) and np.all(below == 3)
    with np.testing.assert_raises(ValueError):
        aia["restore"](img, np.array([[0], [22], [1]]))


def check_figures(work, folder, count):
    expected = sorted((Path("images") / folder).glob("*.*"))
    if folder == "level1":
        followup = {"pilot.csv", "feasibility_counts.csv", "feasibility_cores.csv"}
        expected = [path for path in expected if path.name not in followup]
    assert len(expected) == count
    for path in expected:
        if path.suffix == ".csv":
            assert path.read_text() == (work / path).read_text(), path
        else:
            with Image.open(path) as a, Image.open(work / path) as b:
                assert a.size == b.size
                assert ImageChops.difference(a.convert("RGB"), b.convert("RGB")).getbbox() is None, path


def verify(work):
    aia = runpy.run_path("scripts/aia_level1.py")
    check_methods(aia)
    runpy.run_path("scripts/euvi_level0.py")["main"](
        "data/stereo/20100425_111030_n4euA.fts", work / "images/level0")
    aia["main"]("data/aia", work / "images/level1")
    check_figures(work, "level0", 1)
    check_figures(work, "level1", 7)
    with (work / "images/level1/profiles.csv").open() as f:
        rows = list(csv.DictReader(f))
    for name, *_ in aia["ARTIFACTS"]:
        diff = [float(r["level1_below_dn"]) - float(r["level1_above_dn"])
                for r in rows if r["id"] == name]
        direction = -1 if name == "A4b" else 1
        assert np.all(direction * np.reshape(diff, (5, 10)).mean(axis=1) > 0), name
    (work / "scripts").mkdir()
    shutil.copy("scripts/make_figures.sh", work / "scripts")
    shutil.copytree("images/originals", work / "images/originals")
    subprocess.run(["bash", str(work / "scripts/make_figures.sh")], check=True)
    check_figures(work, "crops", 5)
    check_figures(work, "annotated", 4)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Verification requires assertions; omit -O")
    scratch = ".claude-tmp" if Path(".claude-tmp").is_dir() else "."
    with tempfile.TemporaryDirectory(dir=scratch) as tmp:
        verify(Path(tmp))
    print("Method checks, spike replacements, CSVs and figure pixels verified.")
