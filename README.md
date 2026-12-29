# Classification of Non-Solar Artifacts in Four STEREO/EUVI and SDO/AIA Browse Images

**Author:** MonkeeSage

**Version 2 draft** · 2026-12-29 · First version: 2026-11-09

[Version 2 PDF](stereo-sdo-artifacts-v2.pdf) · [Original v1 PDF](stereo-sdo-artifacts.pdf)

This draft includes the revised case measurements, an exploratory pilot
and a feasibility study of 12 additional AIA exposures. The
[reproduction guide](REPRODUCING.md) lists the available inputs and checks.

## Abstract

We examine five localized, non-solar features in four publicly available
extreme-ultraviolet (EUV) browse images of the Sun: one from the STEREO-A
EUVI 195 Å telescope (2010) and three from SDO/AIA (335 Å in 2013, 193 Å in
2017, and a 304/211/171 Å composite in 2019). We compare each feature with the
artifact taxonomy published by the STEREO Science Center (SSC) [[1](#ref-1)], check
the available neighbouring frames, and examine its morphology at
the pixel level. We then check each feature against the underlying science
data: the EUVI Level-0 frame, and the AIA Level-1 frames together with the
"spikes" files that record what the ground despiking removed. All five are
best explained by **energetic-particle hits on the CCDs**. Peak values
range from 11,874 to 17,051 digital numbers (DN). In the four AIA cases,
despiking removed about 96–99 % of the excess signal in the connected
bright cores. Faint trails remain in the Level-1 images. In each case,
the peak column is brighter on the side facing the horizontal midline
of the image. In one case several parallel trails extend from a
diagonal track. This geometry suggests a detector or readout effect.
Charge-transfer inefficiency is one possible mechanism.

A search independent of trail direction found three additional small
cores in the five original AIA exposures. All three columns were brighter
below the peak, including the one in the lower half. Twelve new exposures
yielded only two qualifying cores, both smaller than five pixels. Neither
sample establishes how often trails reverse across the midline.

## Contents

1. [Introduction](#1-introduction)
2. [Summary](#2-summary)
3. [Data](#3-data)
4. [Results](#4-results)
   - [A1 — STEREO-A EUVI 195 Å, 2010-04-25](#a1)
   - [A2 — SDO/AIA 335 Å, 2013-02-24](#a2)
   - [A3 — SDO/AIA 193 Å, 2017-06-20](#a3)
   - [A4a / A4b — SDO/AIA 304 Å composite, 2019-06-28](#a4)
5. [Discussion: why do the AIA hits have one-sided trails?](#5-discussion-why-do-the-aia-hits-have-one-sided-trails)
6. [Not objects near the Sun](#6-not-objects-near-the-sun)
7. [Testing the midline pattern in other events](#7-testing-the-midline-pattern-in-other-events)

[References](#references)

## 1. Introduction

Not every feature in a solar image is solar. The SSC lists nine artifact
classes for STEREO imagery [[1](#ref-1)]: beacon-compression artifacts [[2](#ref-2)],
stars/planets/comets [[3](#ref-3)], background-subtraction errors [[4](#ref-4)], cosmic rays
[[5](#ref-5)], spacecraft debris [[6](#ref-6)], camera and optics defects such as dust, fibers
and filter light leaks [[7](#ref-7)], spacecraft rolls [[8](#ref-8)], internal reflections [[9](#ref-9)],
and corrupted or blank images [[10](#ref-10)]. NASA's general guide to solar-imager
anomalies adds saturation *bleeding* along detector columns, flare
*blooming* and diffraction, and particle *banding* [[11](#ref-11)]. Most of these
classes also apply to SDO/AIA, which uses back-illuminated 4096×4096 CCDs
read out through four corner amplifiers [[12](#ref-12)–[14](#ref-14)].

Energetic particles, including solar energetic particles and galactic cosmic
rays, deposit charge as they pass through a detector. They usually affect a
single pixel, but at shallow angles of incidence they leave streaks over many
pixels [[5](#ref-5), [15](#ref-15)]. Level-1 AIA data are despiked on the
ground with a neighbour-comparison algorithm. One particle can affect many
pixels, and genuine compact solar brightenings can also trigger the
algorithm [[15](#ref-15)]. A spike flag records a processing decision;
the physical interpretation also depends on location, geometry and timing.

## 2. Summary

| ID | Image | Classification | Confidence |
|----|-------|----------------|------------|
| A1 | EUVI 195 Å, 2010-04-25 | Particle hit; compression may affect shape | High |
| A2 | AIA 335 Å, 2013-02-24 | Particle hit with column trail | Very high |
| A3 | AIA 193 Å, 2017-06-20 | Particle hit with column trail | Very high |
| A4a | AIA 304 Å composite, 2019-06-28 (upper left) | Particle hit with column trail | Very high |
| A4b | AIA 304 Å composite, 2019-06-28 (lower left) | Particle hit with column trail | Very high |

Confidence describes our qualitative assessment of the particle identification.
For A1, the available science image already contains lossy compression.
For AIA, we can also reconstruct the bright cores and compare them with
the residual trails. A2 has the strongest timing evidence. We have high
confidence in a detector-related origin for the trails; the particular
mechanism remains tentative (Section 5).

## 3. Data

| ID | Instrument / channel | Observation (UT) | Image size | Artifact centre (x, y) px |
|----|----------------------|------------------|------------|---------------------------|
| A1 | STEREO-A SECCHI/EUVI 195 Å | 2010-04-25 11:10:30 | 2048² | (2009, 1069) |
| A2 | SDO/AIA 335 Å | 2013-02-24 23:01:40 | 4096² | head (3964, 910) |
| A3 | SDO/AIA 193 Å | 2017-06-20 12:56:17 | 4096² | head (32, 1265) |
| A4a | SDO/AIA 304 Å (red channel of 304/211/171 composite) | 2019-06-28 13:46:29 | 4096² | head (148, 778) |
| A4b | SDO/AIA 304 Å (red channel of 304/211/171 composite) | 2019-06-28 13:46:29 | 4096² | head (58, 3665) |

Coordinates are zero-based from the top-left corner. The table uses
browse JPEG positions. A2 and A3 use the whole second of `T_OBS`
(exposure midpoint); A4 uses `DATE-OBS` (exposure start) for the 304 Å
component. The composite filename time is not its 304 Å exposure time.
The EUVI filename contains `n4euA`, where the "4" marks a full-resolution
science image, not a beacon image [[2](#ref-2)], so beacon compression artifacts do
not apply.

**Method.**
1. Each feature was located in the full-resolution JPEG.
2. Its morphology was examined in nearest-neighbour enlargements.
3. The original study compared the same pixel region in the following
   browse frames. These comparisons are retained as reported observations;
   the neighbouring JPEGs are missing from this archive:
   - EUVI: 11:05:30 and 11:13:00
   - AIA 193: 12:41:17 and 13:09:41
   - AIA composite: 13:46:11 and 14:13:59 (filename times)
4. Each feature was then examined in the science data for the same
   exposure (Level-0 for EUVI, Level-1 plus spikes for AIA), as described
   below.

The 2013 AIA 335 Å image is no longer on the SDO website. It was retrieved
from the Internet Archive, which does not hold the neighbouring 335 Å
browse frames (22:47:16 and 23:17:28). A2's persistence was instead tested
with the Level-1 frames taken 12 s before and after.

For A1, the browse JPEG was also compared with the Level-0 FITS file for
the same exposure, which holds the onboard-processed image and the
on-board processing history in its header [[20](#ref-20)]. Level-0 FITS
files are 2048×2048 unsigned 16-bit images stored bottom row first; the
coordinates quoted below are flipped to top-down for comparison with the
browse image.

For the AIA artifacts, the Level-1 image and spikes file for each exposure
were exported from the JSOC `aia.lev1_euv_12s` series [[21](#ref-21)]. The
exposure times identify the corresponding observations. For A2 the 335 Å frames 12 s
before and after were exported too. Level-1 AIA images are despiked: pixels
judged to be particle hits are replaced with a value estimated from their
neighbours [[15](#ref-15)]. The companion spikes file is a 3×N array giving
each replaced pixel's flat index into the image, its original value, and
its replacement [[15](#ref-15), [22](#ref-22)]. We confirmed that the
replacement values match the Level-1 image at every listed index. Putting
the original values back ("respiking") reconstructs the image immediately
before despiking. Other calibration and onboard processing remain in place.
We locate each core at the brightest restored pixel in a 120×120 search
window around its approximate browse position, clipped at the image edge.
We check the correspondence visually; these offsets are approximate
registrations between images.

**AIA core measurements.** We estimate the background from the median
Level-1 value in a 51×51 box centred on the restored peak. Starting at
the peak, we include restored pixels more than 100 DN above background
that touch the growing region along an edge or corner. This excludes
disconnected spikes in the crop. A connected core can include the base
of a trail and omit detached fragments. Its size is an operational
measurement, not a count of all pixels traversed by a particle.

On that same set of pixels in both images we subtract the background,
set negative differences to zero and sum the excess. The fraction removed
is one minus the Level-1 sum divided by the restored sum. We repeat the
selection at 50 and 200 DN to assess threshold sensitivity. These choices
were made after inspecting the cases. Section 5 describes a separate
measurement of the fainter residual trails.

Crops are square regions upscaled to 600×600 px with nearest-neighbour
sampling, so the original pixels are preserved without interpolation. A2
is shown at native 1:1 scale because its trail is about 490 px long. The
browse figures can be regenerated with ImageMagick 7 using
[`scripts/make_figures.sh`](scripts/make_figures.sh), the Level-0
figure with [`scripts/euvi_level0.py`](scripts/euvi_level0.py), and the
Level-1 figures and measurements with
[`scripts/aia_level1.py`](scripts/aia_level1.py). The FITS files for the original cases are
included in [`data/stereo/`](data/stereo) and [`data/aia/`](data/aia)
(about 48 MB). With dependencies installed, the science measurements
and figures can be regenerated offline:

```sh
./scripts/make_figures.sh
.venv/bin/python -I scripts/euvi_level0.py data/stereo/20100425_111030_n4euA.fts images/level0
.venv/bin/python -I scripts/aia_level1.py data/aia images/level1
```

See the [setup and verification instructions](REPRODUCING.md),
[per-pixel core masks](images/level1/core_pixels.csv),
[threshold checks](images/level1/measurements.csv) and
[column profiles](images/level1/profiles.csv).

## 4. Results

<span id="a1"></span>

### A1 — STEREO-A EUVI 195 Å, 2010-04-25 (middle-right green blob)

[![A1 crop](images/crops/A1_euvi195_2010-04-25.png)](images/crops/A1_euvi195_2010-04-25.png)

*75×75 px region at (1972, 1032), shown at 8×.*
Full-size image: [images/originals/20100425_111030_n4euA_195.jpg](images/originals/20100425_111030_n4euA_195.jpg) ·
Location overview: [annotated](images/annotated/20100425_111030_n4euA_195_annotated.jpg) ·
Source: <https://stereo-ssc.nascom.nasa.gov/browse//2010/04/25/ahead/euvi/195/2048/20100425_111030_n4euA_195.jpg>

**Observations.**
- **Shape:** a cluster, about 25 px across, of very sharp line segments
  reaching the JPEG display limit (255), set at different angles in a
  roughly star-like pattern.
- **Location:** in the faint outer corona near the right edge of the
  field, far from any bright solar structure.
- **Sharpness:** much sharper than anything solar nearby. The
  surrounding background shows the blocky texture of wavelet compression.
- **Persistence:** reported absent from the frames 5 minutes before and
  2.5 minutes after.

[![A1 Level-0 cutout](images/level0/A1_euvi195_level0.png)](images/level0/A1_euvi195_level0.png)

*Level-0 data for the same exposure: 75×75 px region at (1957, 1145),
log-stretched after subtracting the CCD bias, shown at 8×.*
Source: <https://stereo-ssc.nascom.nasa.gov/data/ins_data/secchi/L0/a/img/euvi/20100425/20100425_111030_n4euA.fts>

**Level-0 data.**
- **Shape in Level-0:** the science frame shows the same
  multi-armed pattern at (1994, 1182). The structure therefore predates
  the creation of the browse JPEG.
- **Brightest pixels in the frame:** the hit peaks at 16,382 DN, the
  maximum value in the whole image and higher than any pixel on the solar
  disk. The frame median is 758 DN. All three pixels within 10 DN of
  that maximum lie in this hit, on Level-0 row 1182.
- **No on-board cosmic-ray removal:** the header records `COSMICS = 0`
  and `N_IMAGES = 1`. This was a single 8 s exposure that was not
  cosmic-ray scrubbed.
- **Heavy lossy compression:** the on-board processing steps were
  "IP Trim", "Divide by 2" and **ICER5** (`IP_PROG3 = 95`), with a
  compression factor of 27.2 (`COMPFACT`).

**Discussion.**
- **Ruled out:**
  - Dust on the CCD [[7](#ref-7)] and the COR2 fiber [[7](#ref-7)] are persistent and fixed
    on the detector.
  - Stars and planets [[3](#ref-3)] persist and drift slowly. EUVI also rarely
    records them.
  - Debris [[6](#ref-6)] appears as diffuse, out-of-focus blobs in coronagraphs,
    not as sharp in-focus pixels in the EUV imager.
  - Light leaks [[7](#ref-7)] are faint, extended streaks.
- **What fits:** a cosmic-ray hit, consistent with the SSC example
  images [[5](#ref-5)]. The fragmented, multi-armed shape matches the SSC note that
  "even the full resolution data have some compression applied to them,
  resulting in a small amount of distortion of the brightest cosmic
  rays" [[5](#ref-5)].
- **Compression:** almost all EUVI images are compressed on board with
  the ICER wavelet compressor [[16](#ref-16)]. A 2010 status report lists
  ICER3 as the usual 195 Å setting [[17](#ref-17)], but this frame's
  header shows ICER5 [[20](#ref-20)]. Compression could contribute to
  the arms and the blocky background. The uncompressed exposure is
  unavailable, so we cannot isolate its contribution to the shape.

**Classification:** Energetic-particle hit. The feature appears in
only one of the three sampled browse frames, has
detector-scale sharpness, and matches SSC examples. The Level-0 data
shows that it holds the brightest pixels of the frame, in an exposure that
had no on-board cosmic-ray removal and heavy ICER5 compression. The
remaining doubt is that a single exposure cannot rule out every rare
alternative, such as a brief point-like glint from debris. Such an event
would be unusual for an EUV imager.

<span id="a2"></span>

### A2 — SDO/AIA 335 Å, 2013-02-24 (upper-right blue streak)

[![A2 crop](images/crops/A2_aia335_2013-02-24.png)](images/crops/A2_aia335_2013-02-24.png)

*600×600 px region at (3496, 860), native 1:1 scale. The dark feature at
the lower left of the crop is solar limb structure, not part of the artifact.*
Full-size image: [images/originals/20130224_230140_4096_0335.jpg](images/originals/20130224_230140_4096_0335.jpg) ·
Location overview: [annotated](images/annotated/20130224_230140_4096_0335_annotated.jpg) ·
Source: <https://web.archive.org/web/20250124020907if_/https://sdo.gsfc.nasa.gov/assets/img/browse/2013/02/24/20130224_230140_4096_0335.jpg>

**Observations.**
- **Head:** a short, bright hooked head about 15 px long.
- **Trail:** a faint trail 1–2 px wide running straight down a single
  column for about 490 px (y ≈ 910 → 1400).
- **Location:** off-limb, in the dim corona.

[![A2 Level-1 vs respiked](images/level1/A2_level1_vs_respiked.png)](images/level1/A2_level1_vs_respiked.png)

*Level-1 data for the same exposure, 600×600 px region at (3496, 765),
native scale. Left: Level-1 as distributed (despiked). Right: respiked with
the original values from the spikes file. Same log stretch for both. The
scattered dots on the right are ordinary single-pixel hits that despiking
removed.*
Data: JSOC `aia.lev1_euv_12s`, T_OBS 2013-02-24T23:01:40.078 [[21](#ref-21)]

**Level-1 and spikes data.**
- **The hit:** respiking shows an L-shaped track about 20 px long, with
  its head at Level-1 (3967, 915). Its brightest pixel originally held
  16,857 DN against a local median of 1 DN.
- **Despiking:** 75 of 79 core pixels were flagged, removing 96.22 % of
  the core excess. The restored peak position now holds 4 DN. Another
  pixel in the track remains the brightest in the Level-1 frame (9,868 DN).
- **Persistence (12 s cadence):** in a 40×40 box around the same position,
  the restored maxima 12 s before and after are 207 and 454 DN.
  The corresponding whole-frame maxima **after despiking** are 635
  and 595 DN.

**Discussion.**
- **Head:** the hooked track is typical of a particle crossing the
  detector at a shallow angle [[5](#ref-5), [15](#ref-15)].
- The sharp bend, column alignment and absence of a comparable feature
  in the adjacent exposures strongly disfavor a comet or persistent
  defect. No bright solar source is evident at this position. Overflow
  from the hit itself remains a candidate contributor to the trail.

**Classification:** Energetic-particle hit with a column-direction trail.

<span id="a3"></span>

### A3 — SDO/AIA 193 Å, 2017-06-20 (upper-left orange blob and streak)

[![A3 crop](images/crops/A3_aia193_2017-06-20.png)](images/crops/A3_aia193_2017-06-20.png)

*100×100 px region at (0, 1225), shown at 6×.*
Full-size image: [images/originals/20170620_125617_4096_0193.jpg](images/originals/20170620_125617_4096_0193.jpg) ·
Location overview: [annotated](images/annotated/20170620_125617_4096_0193_annotated.jpg) ·
Source: <https://sdo.gsfc.nasa.gov/assets/img/browse/2017/06/20/20170620_125617_4096_0193.jpg>

**Observations.**
- **Head:** an irregular, multi-pixel head about 14 px wide.
- **Trail:** a trail about 35 px long running straight down the column.
- **Location:** in a faint off-limb region near the left edge
  of the image.
- **Persistence:** reported absent from the frames 15 minutes before and
  13 minutes after.

[![A3 Level-1 vs respiked](images/level1/A3_level1_vs_respiked.png)](images/level1/A3_level1_vs_respiked.png)

*Level-1 data for the same exposure, 100×100 px region at (0, 1239), shown
at 6×. Left: Level-1 as distributed (despiked). Right: respiked.*
Data: JSOC `aia.lev1_euv_12s`, T_OBS 2017-06-20T12:56:17.843 [[21](#ref-21)]

**Level-1 and spikes data.**
- **The hit:** respiking shows a single very bright point at Level-1
  (30, 1264), surrounded by a small splash of fainter pixels. The point
  originally held 17,051 DN against a local median of 20 DN.
- **Despiking:** 41 of 62 core pixels were flagged, removing 96.98 % of
  the core excess. The peak position retained 441 DN. The downward
  trail is visible in both panels.

**Classification:** Energetic-particle hit with a column-direction trail.

<span id="a4"></span>

### A4a / A4b — SDO/AIA 304/211/171 composite, 2019-06-28 (upper-left and lower-left red blobs and streaks)

[![A4a crop](images/crops/A4a_aia304_2019-06-28_upper.png)](images/crops/A4a_aia304_2019-06-28_upper.png)

*A4a: 150×150 px region at (73, 755), shown at 4×.*

[![A4b crop](images/crops/A4b_aia304_2019-06-28_lower.png)](images/crops/A4b_aia304_2019-06-28_lower.png)

*A4b: 100×100 px region at (8, 3600), shown at 6×.*

Full-size image: [images/originals/20190628_140035_4096_304211171.jpg](images/originals/20190628_140035_4096_304211171.jpg) ·
Location overview: [annotated](images/annotated/20190628_140035_4096_304211171_annotated.jpg) ·
Source: <https://sdo.gsfc.nasa.gov/assets/img/browse/2019/06/28/20190628_140035_4096_304211171.jpg>

**Observations.**
- **A4a:** a head at (148, 778) with a trail about 110 px long running
  *down* the column.
- **A4b:** a head at (58, 3665) with a trail about 35 px long running
  *up* the column.
- **Channel:** both features appear red in the composite. The
  304 Å channel was exposed 8 s after the
  211 Å and 171 Å exposures (13:46:29 vs 13:46:21).
- **Persistence:** neither was reported in the two comparison composites.
  The filename spacing alone does not establish the 304 Å cadence.

[![A4a Level-1 vs respiked](images/level1/A4a_level1_vs_respiked.png)](images/level1/A4a_level1_vs_respiked.png)

*A4a in Level-1 data, 150×150 px region at (91, 779), shown at 4×. Left:
despiked. Right: respiked.*

[![A4b Level-1 vs respiked](images/level1/A4b_level1_vs_respiked.png)](images/level1/A4b_level1_vs_respiked.png)

*A4b in Level-1 data, 100×100 px region at (33, 3680), shown at 6×. Left:
despiked. Right: respiked.*
Data: JSOC `aia.lev1_euv_12s` 304 Å, DATE-OBS 2019-06-28T13:46:29.129,
the time printed on the browse image [[21](#ref-21)]

**Level-1 and spikes data.**
- **A4a:** respiking shows a straight diagonal track about 15 px long,
  with its head at Level-1 (166, 816) and a peak of 11,874 DN. Despiking
  flagged 49 of 54 core pixels and removed 99.26 % of the core excess.
  The peak position retained 38 DN. **Several parallel trails** run
  down the columns from different positions along the diagonal track.
- **A4b:** respiking shows a bright compact blob at Level-1 (83, 3705),
  peaking at 16,069 DN, with a spray of fainter flagged pixels below and
  to its left. Despiking flagged 22 of 25 core pixels and removed 99.26 %
  of the core excess. The peak position retained 67 DN. Its trail runs
  *up* the column and is the faintest of the four (Section 5).

**Discussion.**
The 304 Å science frame establishes that both structures predate the
colour composite. The other channels sample different plasma temperatures
and exposure times, and their FITS data are absent here. Colour alone
cannot exclude a solar source. The stronger evidence is the sharp
structure on a background near 0 DN and the opposing column trails
in the same exposure.

**Classification (both):** Energetic-particle hits with column-direction trails.

## 5. Discussion: why do the AIA hits have one-sided trails?

In A4a the restored track runs diagonally for about 15 pixels. Several
vertical trails extend from different points along it. A single straight
particle path cannot readily explain both orientations. The four cases
also share a directional pattern: **the brighter side of the peak column
faces the horizontal midline of the image**.

**Measurement.** We measure the residual signal in the distributed
Level-1 image, holding the column fixed at the restored peak x. We skip
the central 51 rows to avoid the bright track. For each row 26–75 pixels
above and below the peak, we subtract the median of 22 reference pixels
in the same row, 10–20 columns to either side. We average the 50 signed
differences on each side. A small negative value means that the column
was slightly fainter than its local reference. This samples one column
even where several trails are visible.

| ID | Restored peak y | Above (DN) | Below (DN) | Brighter side |
|----|---------------:|-----------:|-----------:|---------------|
| A2 | 915 | 0.31 | 7.29 | Down |
| A3 | 1264 | −0.01 | 13.54 | Down |
| A4a | 816 | −0.19 | 14.01 | Down |
| A4b | 3705 | 1.85 | 0.07 | Up |

The [profiles](images/level1/profiles.csv) show that the brighter side
remains the same in each successive ten-row bin for each case. A4b has
the smallest contrast and is the only lower-half example. These are
four conspicuous features selected from three exposures, two from the
same frame. We cannot estimate the frequency of this pattern or assign
it a chance probability from this sample.

The fraction of core excess removed is less sensitive to threshold than the pixel
counts. For example, A3's connected region shrinks from 79 to 25 pixels
as the threshold rises from 50 to 200 DN, while the fraction removed
changes from 96.53 % to 98.12 %. These fractions describe the selected
bright cores only. The column profiles exclude those cores, so we do
not infer a decay length from the transition between track and trail.

**Browse processing.** The Level-1 images demonstrate that the trails
can survive despiking. Similar structures in the JPEGs do not establish
which processing steps produced each browse image. Display scaling,
registration, resampling and compression can all change the visibility
of faint pixels. The processing history, including that of the archived
2013 image, remains unresolved. Browse lengths in Section 4 are visual
estimates, with no common detection threshold.

**Mechanism.** Two possible contributors are:
- **Saturation bleeding** [[11](#ref-11)]: charge overflowing a full
  pixel spills into its column neighbours. It is usually described as
  extending both ways along the column.
- **Charge-transfer inefficiency (CTI)**: radiation-damage traps
  capture part of a bright charge packet during readout and release it
  later into pixels farther from the readout register. Reference
  [[19](#ref-19)] describes this mechanism in a different CCD instrument.

The AIA CCD is split into four 2048×2048 quadrants, each read out through
its own corner amplifier [[14](#ref-14)]. If the parallel transfer runs
toward the top edge in the upper half and toward the bottom edge in the
lower half, then every trail here lies on the side *away from* its readout
register, consistent with delayed release. We have not verified the
mapping from Level-1 rows to the parallel registers for each camera.
High values in DN alone also do not establish full-well saturation.
The observations support a detector or readout effect, but they do not
distinguish CTI from asymmetric overflow or other readout effects.
No comparable trail is apparent in the compressed EUVI cutout.

## 6. Not objects near the Sun

Features like these are regularly mistaken for real objects near the Sun,
and sometimes promoted as UFOs or alien spacecraft. In 2003 the SOHO team
responded to such claims with a tongue-in-cheek guide to making a "UFO".
The guide enlarges and smooths one of the cosmic-ray marks found in almost
every SOHO EUV image into a saucer [[23](#ref-23)]. In 2012 a "jointed
spaceship" in a SOHO/LASCO C2 image was identified by the Naval Research
Laboratory as "merely a collection of streaks left by cosmic rays",
pointing out that "these artifacts do not persist from image to image"
[[24](#ref-24)]. Other artifact classes are misread the same way. A
geometric "object" in STEREO HI2-B data in December 2011 turned out to be
an internal reflection of Venus [[25](#ref-25)], and corrupted images can
superimpose data from different telescopes [[10](#ref-10)].

Several complementary observations favor particle hits. The sharp,
bright structures occur in faint off-limb regions. A2 disappears in
both adjacent exposures, whereas a slowly moving object would ordinarily
persist nearby. For the others, the reported browse comparisons leave
gaps in which a short-lived event could have occurred.

The strongest geometric evidence comes from the AIA trails. They follow
detector columns even where the bright track crosses those columns at
an angle. Despiking also removes most of the core excess. These clues
are related: the algorithm responds to the same sharp local contrasts
visible in the figures. The three AIA case frames contain 15,713–51,876
flagged **pixels** each [[21](#ref-21)]; the number of distinct impacts
cannot be read directly from those counts. For EUVI, the exceptionally
bright, compact cluster and the known effects of onboard compression
support the identification, with greater uncertainty about its shape.

Taken literally, the features would also be implausibly large. One AIA
pixel spans about 435 km at the Sun's distance (0.6 arcsec at 1 AU), so
A2's browse-image trail of about 490 px would be an object roughly
210,000 km long, about 15 % of the Sun's diameter, if it were near the Sun.

## 7. Testing the midline pattern in other events

The four AIA cases were chosen because they were conspicuous in browse
images. To test whether their pattern extends to other events, we searched
for bright cores without using trail direction. We first searched the five
existing AIA exposures, then applied the same selection to 12 additional
exposures. These stages cover 17 distinct AIA frames in total.

### 7.1 Selection and exploratory pilot

We searched the restored images for peaks of at least 5,000 DN, at least
1,850 pixels from the image centre and 75 pixels from a quadrant edge.
The radial cut approximates an off-limb region. A peak had to be the
maximum in a finite 151×151 window, with ties resolved in row order.
We required a local Level-1 median of at most 100 DN. We used the
connected core from Section 3, rejecting cores that touched the 51×51
boundary or had another pixel of at least 1,000 DN outside the core
in the larger window. These cuts can exclude extended tracks.

In the pilot we excluded a 201×201 square around each published peak in
its own frame and counted the shared A4 exposure once. We measured the
Section 5 profiles at each accepted peak. Inward contrast is the mean
toward the horizontal midline minus the mean away from it. For the
adjusted value we subtracted the average inward contrast measured 50
columns to either side at the same height.

| JSOC record | Quadrant | Peak DN | Core pixels | Inward DN | Adjusted DN |
|---|---|---:|---:|---:|---:|
| 78809615 | Upper right | 17,059 | 3 | +0.43 | +0.040 |
| 78809629 | Upper left | 15,388 | 3 | +0.49 | +0.605 |
| 194794212 | Lower left | 12,158 | 9 | −0.39 | −0.430 |

All three columns were brighter below the peak. The lower-left candidate
therefore points away from the midline. One control reached +0.60 DN,
comparable to the observed contrasts. Both upper candidates came from
the 335 Å frames flanking A2. The lower candidate came from the 304 Å
frame. Camera and date vary with image half, so this comparison cannot
isolate a detector effect. The [pilot measurements](images/level1/pilot.csv)
also show that a high peak can occur in a small core.

### 7.2 Feasibility study in 12 new exposures

We selected four observing times in advance and matched 335, 193 and
304 Å observations from cameras 1, 2 and 4 respectively. For each target
we chose the nearest exposure midpoint within 60 seconds with zero
quality flags, positive exposure and both JSOC segments. All matches
were within 6.17 seconds. All 24 FITS data extensions passed checksum
and data sum checks. All 286,792 listed replacements matched Level-1
pixels. The table uses actual UTC midpoints at archive query precision.
Bright pixels are restored pixels at or above 5,000 DN before spatial cuts.

| UTC midpoint | Å | JSOC record | Spikes | Bright pixels | Cores |
|---|---:|---:|---:|---:|---:|
| 2013-01-05 00:00:04.07 | 335 | 76254317 | 8,564 | 0 | 0 |
| 2013-01-04 23:59:55.84 | 193 | 76254311 | 1,239 | 11,750 | 0 |
| 2013-01-04 23:59:56.58 | 304 | 76254312 | 7,297 | 0 | 0 |
| 2017-03-16 05:00:02.08 | 335 | 152803482 | 39,122 | 0 | 0 |
| 2017-03-16 05:00:05.84 | 193 | 152803483 | 9,126 | 2 | 0 |
| 2017-03-16 04:59:54.57 | 304 | 152803477 | 39,527 | 0 | 0 |
| 2019-05-06 10:00:02.08 | 335 | 192041658 | 2,033 | 1 | 1 |
| 2019-05-06 09:59:53.83 | 193 | 192041652 | 716 | 1,245 | 1 |
| 2019-05-06 09:59:54.58 | 304 | 192041653 | 2,232 | 19 | 0 |
| 2013-08-17 15:00:04.07 | 335 | 87508463 | 87,452 | 0 | 0 |
| 2013-08-17 14:59:55.84 | 193 | 87508457 | 13,275 | 13,773 | 0 |
| 2013-08-17 14:59:56.57 | 304 | 87508458 | 76,209 | 107 | 0 |

The radial cut excluded 26,895 of 26,897 bright pixels. The other two
passed every remaining cut. Relaxing the isolation threshold from 1,000
to 2,000 DN yielded the same two cores. Ten valid frames yielded none.

| JSOC record | Quadrant | Peak (x, y) | Peak DN | Local median DN | Core pixels |
|---|---|---|---:|---:|---:|
| 192041658 | Lower right | (3710, 3624) | 5,834 | 0 | 4 |
| 192041652 | Upper right | (2348, 162) | 5,738 | 8 | 1 |

**Stopping decision.** The [study plan](STUDY.md) required at least nine
usable frames, candidates in both halves and at least one core of 25
pixels or more before measuring profiles. The last condition failed.
We stopped without measuring trail direction in these 12 exposures.
Both candidates came from 6 May 2019, in different channels.

### 7.3 What the additional data establish

The original four cores contained 25–79 pixels. Across the two searches,
the five additional cores contained only 1–9 pixels. The follow-up
therefore leaves the direction of trails from comparably large tracks
untested. The scarcity of large cores under these cuts constrains the
survey design. It gives no estimate of the frequency of particle hits
or of the likelihood that a trail faces the midline.

A future search could test how peak threshold affects the yield of large
cores while holding the radial cut fixed. If the selection changes,
the four feasibility dates should remain development data. A fresh
sample would be needed to test the revised rule.

The [record manifest](feasibility_metadata.csv), [selection counts](images/level1/feasibility_counts.csv)
and [core measurements](images/level1/feasibility_cores.csv) document
the new observations. The [reproduction guide](REPRODUCING.md) gives
the commands for both searches.

## References

1. <span id="ref-1"></span>STEREO Science Center, "Image artifacts." <https://stereo-ssc.nascom.nasa.gov/artifacts/artifacts.shtml>
2. <span id="ref-2"></span>STEREO Science Center, "Image artifacts – Beacon data." <https://stereo-ssc.nascom.nasa.gov/artifacts/artifacts_beacon.shtml>
3. <span id="ref-3"></span>STEREO Science Center, "Image artifacts – Stars, planets, and comets." <https://stereo-ssc.nascom.nasa.gov/artifacts/artifacts_planets.shtml>
4. <span id="ref-4"></span>STEREO Science Center, "Image artifacts – Background subtraction." <https://stereo-ssc.nascom.nasa.gov/artifacts/artifacts_background.shtml>
5. <span id="ref-5"></span>STEREO Science Center, "Image artifacts – Cosmic rays." <https://stereo-ssc.nascom.nasa.gov/artifacts/artifacts_cosmic_rays.shtml>
6. <span id="ref-6"></span>STEREO Science Center, "Image artifacts – Debris." <https://stereo-ssc.nascom.nasa.gov/artifacts/artifacts_debris.shtml>
7. <span id="ref-7"></span>STEREO Science Center, "Image artifacts – Telescope and camera defects." <https://stereo-ssc.nascom.nasa.gov/artifacts/artifacts_camera.shtml>
8. <span id="ref-8"></span>STEREO Science Center, "Image artifacts – Spacecraft rolls." <https://stereo-ssc.nascom.nasa.gov/artifacts/artifacts_rolls.shtml>
9. <span id="ref-9"></span>STEREO Science Center, "Image artifacts – Internal reflections." <https://stereo-ssc.nascom.nasa.gov/artifacts/artifacts_reflections.shtml>
10. <span id="ref-10"></span>STEREO Science Center, "Image artifacts – Corrupted and blank images." <https://stereo-ssc.nascom.nasa.gov/artifacts/artifacts_corrupted.shtml>
11. <span id="ref-11"></span>Hill, S. (2019), "Artifacts and Other Imaging Anomalies Taken by NASA's Solar Imagers," NASA *The Sun Spot* blog. <https://science.nasa.gov/blogs/the-sun-spot/2019/02/08/artifacts-and-other-imaging-anomalies-taken-by-nasas-solar-imagers/>
12. <span id="ref-12"></span>Lemen, J. R., Title, A. M., Akin, D. J., Boerner, P. F., et al. (2012), "The Atmospheric Imaging Assembly (AIA) on the Solar Dynamics Observatory (SDO)," *Solar Physics* 275, 17–40. <https://doi.org/10.1007/s11207-011-9776-8>
13. <span id="ref-13"></span>Boerner, P., Edwards, C., Lemen, J., Rausch, A., et al. (2012), "Initial Calibration of the Atmospheric Imaging Assembly (AIA) on the Solar Dynamics Observatory (SDO)," *Solar Physics* 275, 41–66. <https://doi.org/10.1007/s11207-011-9804-8>
14. <span id="ref-14"></span>Clapp, M., Lang, J., Pool, P., Morris, D., et al. (2017), "Systems approach to the design of the CCD sensors and camera electronics for the AIA and HMI instruments on Solar Dynamics Observatory," *Proc. SPIE* 10565 (ICSO 2010). <https://doi.org/10.1117/12.2309196>
15. <span id="ref-15"></span>Young, P. R., Viall, N. M., Kirk, M. S., Mason, E. I., Chitta, L. P. (2021), "An Analysis of Spikes in Atmospheric Imaging Assembly (AIA) Data," *Solar Physics* 296, 181. <https://doi.org/10.1007/s11207-021-01929-8> (arXiv: <https://arxiv.org/abs/2108.02624>)
16. <span id="ref-16"></span>Wuelser, J.-P., et al. (2007), EUVI status presentation, STEREO Science Working Group, March 2007. <https://stereoftp.nascom.nasa.gov/meetings/SWG/SWG_Mar_2007/wuelser/swg.pdf>
17. <span id="ref-17"></span>Howard, R. A. (2010), SECCHI status report, STEREO Science Working Group, 23 March 2010. <https://stereo.nascom.nasa.gov/meetings/SWG/SWG_Mar_2010/swg_secchi_status_20100323_howard.pdf>
18. <span id="ref-18"></span>Wuelser, J.-P., Lemen, J. R., Tarbell, T. D., Wolfson, C. J., et al. (2004), "EUVI: the STEREO-SECCHI extreme ultraviolet imager," *Proc. SPIE* 5171, 111. <https://doi.org/10.1117/12.506877>; see also Howard, R. A., et al. (2008), "Sun Earth Connection Coronal and Heliospheric Investigation (SECCHI)," *Space Science Reviews* 136, 67–115. <https://doi.org/10.1007/s11214-008-9341-4>
19. <span id="ref-19"></span>Townsley, L. K., Broos, P. S., Nousek, J. A., Garmire, G. P. (2002), "Modeling charge transfer inefficiency in the Chandra Advanced CCD Imaging Spectrometer," *Nuclear Instruments and Methods in Physics Research A* 486, 751–784. <https://doi.org/10.1016/S0168-9002(01)02156-8>
20. <span id="ref-20"></span>STEREO Science Center, SECCHI Level-0 data archive, EUVI-A file `20100425_111030_n4euA.fts`. <https://stereo-ssc.nascom.nasa.gov/data/ins_data/secchi/L0/a/img/euvi/20100425/20100425_111030_n4euA.fts>
21. <span id="ref-21"></span>Joint Science Operations Center (JSOC), Stanford University, SDO/AIA data series `aia.lev1_euv_12s`, image and spikes segments for records 78809615, 78809622 and 78809629 (335 Å, 2013-02-24), 157692406 (193 Å, 2017-06-20) and 194794212 (304 Å, 2019-06-28). Section 7.2 lists the 12 additional records. Exported via <http://jsoc.stanford.edu/ajax/exportdata.html>
22. <span id="ref-22"></span>aiapy documentation, `aiapy.calibrate.respike`. <https://aiapy.readthedocs.io/en/stable/api/aiapy.calibrate.respike.html>
23. <span id="ref-23"></span>Boyle, A. (2003), "Scientists show how to make a UFO," msnbc.com / NBC News, 24 January 2003. <https://www.nbcnews.com/id/wbna3077760>
24. <span id="ref-24"></span>Wolchover, N. (2012), "UFO Spaceship Orbiting the Sun, or a Camera Glitch?," Life's Little Mysteries / Live Science, republished by NBC News, 26 April 2012. <https://www.nbcnews.com/news/amp/wbna47190227>
25. <span id="ref-25"></span>STEREO Science Center, "Triangular shaped object in STEREO data explained." <https://stereo-ssc.nascom.nasa.gov/artifacts/triangle/index.shtml>
