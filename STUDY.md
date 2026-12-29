# Do AIA column trails reverse across the horizontal midline?

Proposed protocol before retrieval. The [pilot](PILOT.md) found three
small cores, all brighter below. The four paper cases have much larger
cores. We need examples of both sizes in both halves to separate a
directional effect from selection for unusually visible trails.

## Sampling and stopping

[Target times](study_targets.csv) cover one date per month in each case
year (2013, 2017, 2019), excluding all pilot dates. Each epoch requests
335, 193 and 304 Å within the same two-minute window. This samples
cameras 1, 2 and 4 as identified in the bundled headers. Channel and
camera remain confounded. These are proposed times, not verified records.

1. Start with the 12 feasibility rows only. Request metadata first for
   JSOC aia.lev1_euv_12s. Match the nearest T_OBS within ±60 seconds
   of UTC target, requiring the listed wavelength and camera, QUALITY
   zero, positive EXPTIME and both image and spikes segments. The image
   segment resolves to image_lev1.fits. See the selected records in
   [feasibility_metadata.csv](feasibility_metadata.csv).
   Break ties by earlier time then smaller record number. Log actual
   times, record IDs, quality, exposure, NSPIKES and missing rows.
   Do not substitute dates or select on spike count.
2. After agreement on retrieval, obtain both FITS segments per selected
   record. Validate dimensions and replacements as in the paper. Keep
   failed checks separate from valid frames with zero events. Retain
   valid channels if a companion channel is missing. One three-channel
   epoch is roughly 26 MB based on local pairs, about 104 MB for four.
3. Before viewing profiles, count usable frames, candidates by quadrant
   and size, and rejections at each step. Pause if fewer than 9 frames
   pass, either half is empty, or no core has ≥25 pixels. Review yield
   and costs before extending. If selection changes, retain feasibility
   data for development only and freeze a new plan before new data.
4. Otherwise propose the remaining 96 rows as a fixed extension. Include
   feasibility rows if rules stay unchanged. Stop at 36 scheduled epochs
   regardless of signal. This is a resource ceiling (~0.94 GB total),
   without a power guarantee. No extension is automatic.

## Candidate selection

Apply the [pilot cuts](PILOT.md#selection-and-measurement) unchanged to
all four quadrants. Exclude the five bundled records entirely. Use the
restored image to locate peaks and the distributed image to measure
residuals. Count threshold pixels separately from distinct peak windows.
Log losses to geometry, invalid data, nonmaximum, high background,
boundary contact and isolation in that order. Preserve all qualifying
events, including ties in measured contrast. Never fill quadrant quotas
by choosing extra frames.

Predefine core sizes 1–9, 10–24 and ≥25 pixels and peak bands below
and at least 10,000 DN. Report counts and contrasts for each. A secondary
run raises the unrelated-pixel rejection threshold from 1,000 to 2,000 DN
to assess crowding sensitivity. Keep the original run primary.

## Direction test

For each event compute the paper's signed row contrasts at offsets 26–75.
Take below minus above in the upper half and above minus below in the
lower half. Subtract the mean of the same statistic at x ± 50. Positive
values face the midline. Retain unadjusted and control values separately.
Report the left-minus-right control difference and repeat with each
control alone to expose sensitivity to local structure.

Average adjusted values within each epoch, camera and half. Within each
camera and half average contributing epochs equally, then weight the
three cameras equally per half. Empty cells carry no measured contrast.
The estimand concerns qualifying events in occupied cells. Report cell
coverage and show camera-specific estimates to expose heterogeneity.

Resample entire dates jointly across channels and halves 10,000 times
with replacement (NumPy default_rng seed 20261229). Recompute both
means per draw. Report percentile 95% intervals and the count of draws
missing any camera-half estimate. Treat results as descriptive if any
camera-half has fewer than ten contributing dates or over 1% of draws
are incomplete. Otherwise use complete draws and require both lower
interval endpoints above zero for evidence of an average reversal.
The two lower bounds each use a 2.5% tail. Report uncertainty even when
the direction test fails. Treat size, brightness, quadrant and isolation
comparisons as exploratory. No inference about particle identity or CTI
follows from reversal alone.
