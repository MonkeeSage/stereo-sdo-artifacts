# Reproducing the v2 draft

The scripts use local inputs and make no network requests. Run from the
repository root. The checked environment used Python 3.14.10, the direct
dependency versions in [requirements.txt](requirements.txt), Bash and
ImageMagick 7.1.2-39 (`magick`). The requirements file does not lock
transitive dependencies. For a fresh environment with a local wheel
collection, substitute its directory below:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --no-index --find-links=/path/to/wheels -r requirements.txt
```

## Verify without replacing tracked outputs

```sh
.venv/bin/python -I scripts/verify.py
```

The verifier tests connectivity, the threshold boundary, exclusion of
the central rows, fixed-column sampling and rejection of mismatched
spikes. It regenerates the products in a temporary directory, compares
the CSV contents and decoded figure pixels, and checks the direction
of the mean contrast in five consecutive ten-row bins. Rendering
differences across ImageMagick versions, fonts or JPEG libraries can
affect pixel comparisons, particularly the overview labels. A passing
check establishes reproducibility of the calculations; classification
and physical interpretation still require judgment.

## Regenerate tracked outputs

```sh
./scripts/make_figures.sh
.venv/bin/python -I scripts/euvi_level0.py data/stereo/20100425_111030_n4euA.fts images/level0
.venv/bin/python -I scripts/aia_level1.py data/aia images/level1
```

The AIA script checks each spikes segment against `NSPIKES`, rejects
duplicate or out-of-bounds indices, and verifies every replacement DN
against the Level-1 image before restoring the original values. It prints
the A2 neighbouring-frame comparison. The EUVI script prints header
settings, maximum, median and near-maximum pixel locations.

| Product | Interpretation |
|---|---|
| [measurements.csv](images/level1/measurements.csv) | One row per case and threshold. Use 100 DN for the paper. The Level-1 value at the restored peak can differ from the Level-1 frame maximum. Column measurements are independent of core threshold. |
| [core_pixels.csv](images/level1/core_pixels.csv) | Sparse mask: each row is one selected pixel at 100 DN above background, with zero-based top-down coordinates, both values and a replacement flag. |
| [profiles.csv](images/level1/profiles.csv) | One row per case and absolute distance from the peak. Both values are signed, background-subtracted Level-1 DN. |

The [methods](README.md#3-data) describe the selection and
[Section 5](README.md#5-discussion-why-do-the-aia-hits-have-one-sided-trails)
defines the profile. Crop lengths quoted from the browse images are
approximate visual estimates. The original PDF is a v1 snapshot. The v2 PDF includes Section 7.
The case verifier does not check either PDF.

## Input coverage

All four subject JPEGs are in `images/originals/`. A1 uses the EUVI
Level-0 frame in `data/stereo/`. For each JSOC record in the table,
`data/aia/` contains the `image_lev1` and `spikes` FITS segments of
`aia.lev1_euv_12s`.

| Case | Record(s) | Temporal coverage available locally |
|---|---|---|
| A1 | EUVI 195 Å, 2010-04-25 11:10:30 UT | Subject only |
| A2 | 78809615, **78809622**, 78809629 | 335 Å at −12, 0 and +12 s |
| A3 | 157692406 | 193 Å subject only |
| A4a and A4b | 194794212 | Same 304 Å exposure |

The following v1 browse comparisons cannot be independently repeated
from this checkout. Times are UT on each case date:

- A1: 11:05:30 and 11:13:00, EUVI-A 195 Å.
- A3: 12:41:17 and 13:09:41, AIA 193 Å.
- A4: 13:46:11 and 14:13:59, AIA 304/211/171 composite **filename**
  times. Check the embedded 304 Å timestamps before inferring cadence
  or treating the three composites as distinct 304 Å exposures.

The A4 composite contains colour information but the separate 211 and
171 Å science frames are absent. The bundled files also cannot establish
the precise browse pipeline or the detector register orientation.
Those questions remain open in this draft.

## Section 7 follow-up

The pilot uses the original five AIA pairs. For the additional study,
place the 12 pairs in [the manifest](feasibility_metadata.csv) under
`data/aia/feasibility/` using the original naming pattern. Each record
needs `aia.lev1_euv_12s.RECORD.image_lev1.fits` and
`aia.lev1_euv_12s.RECORD.spikes.fits`. These are separate inputs from
the original five pairs. Run the following from the repository root.

```sh
.venv/bin/python -I -B scripts/trail_pilot.py | diff - images/level1/pilot.csv
.venv/bin/python -I -B scripts/feasibility.py
```

The second command rewrites the counts and cores CSVs under images/level1.
The expected result is PAUSE. No new profiles are generated. See the
[pilot](PILOT.md), [protocol](STUDY.md) and [feasibility results](FEASIBILITY.md).
