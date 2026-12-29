# AIA feasibility result — pause before profile analysis

All 12 [selected records](feasibility_metadata.csv) passed validation.
The 24 FITS data extensions passed checksum and data sum checks. The
headers matched the requested segment, record, wavelength, camera,
quality, exposure, observation time (within 0.01 s) and spike count.
All 286,792 spike replacements matched the distributed images.

Of 26,897 restored pixels at or above 5,000 DN, 26,895 were inside the
1,850-pixel exclusion radius. Both remaining pixels passed every other
cut. They belong to separate exposures at the same epoch on 2019-05-06.
The 2,000 DN isolation sensitivity run returned the same two cores.

| Record | Channel | Quadrant | Peak DN | Core pixels |
|---|---|---|---:|---:|
| 192041658 | 335 Å | Lower right | 5,834 | 4 |
| 192041652 | 193 Å | Upper right | 5,738 | 1 |

Both fall in the 1–9 pixel and lower brightness groups. All other
quadrant and size combinations are empty. Ten valid exposures had no
candidates. The [protocol](STUDY.md) requires at least one core with
25 or more pixels. No directional profiles were computed. With one
epoch and different cameras in each half, reversal cannot be assessed.

Before any extension, evaluate a lower peak threshold using core sizes,
backgrounds and candidate counts only. Keep the radius fixed initially
to avoid introducing bright solar structure. If selection changes,
reserve these four dates for development and specify the new rules
before collecting fresh data.

Run from the repository root with the 24 files in data/aia/feasibility/
and the paper's Python environment. The script stops on a validation
error and cross-checks the primary selection against the pilot code.

```sh
.venv/bin/python -I -B scripts/feasibility.py
```

The [counts](images/level1/feasibility_counts.csv) give sequential
rejections per record. The last two columns partition geometry losses,
with radius checked first. The [cores](images/level1/feasibility_cores.csv)
include both isolation thresholds. A primary flag of 1 marks the stricter
selection. Coordinates are zero-based from the top left.
