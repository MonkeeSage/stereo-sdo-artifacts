# Exploratory test of AIA column trails

Only three additional candidates qualified in the five bundled exposures.
The two upper-half candidates came from the 335 Å frames flanking A2.
The sole lower-half candidate came from the 304 Å exposure. Neither
the A2 exposure nor the 193 Å exposure contributed a new candidate.

| Record | Quadrant | Core pixels | Inward contrast (DN) | After control subtraction (DN) |
|---|---|---:|---:|---:|
| 78809615 | Upper right | 3 | +0.43 | +0.040 |
| 78809629 | Upper left | 3 | +0.49 | +0.605 |
| 194794212 | Lower left | 9 | −0.39 | −0.430 |

All three peak columns were brighter below the peak. The direction did
not reverse in the lower half. One control reached +0.60 DN, comparable
to the measured differences. These results give little evidence for a
general midline preference. They also leave the original observations
intact. The new cores contain 3–9 pixels versus 25–79 in the case study.

## Selection and measurement

Run from the repository root using the [v2 environment](REPRODUCING.md).

```sh
.venv/bin/python -I -B scripts/trail_pilot.py | diff - images/level1/pilot.csv
```

Each unique exposure enters once. Use restored peaks ≥5,000 DN at least
1,850 pixels from image centre (a geometric off-limb proxy) and 75 pixels
from quadrant edges. Exclude a 201×201 square around each published peak
in its exposure. Require finite values and a central maximum in a 151×151
box (first in row order wins ties). Require a 51×51 Level-1 median ≤100 DN.
Apply the paper's connected core rule at 100 DN excess. Reject boundary
contact and any restored pixel ≥1,000 DN outside the core in the larger
box. This symmetric isolation cut may preferentially reject extended
tracks or crowded frames. Candidates have no independent particle labels.

Use the paper's Level-1 row subtraction at distances 26–75. Inward contrast
is the mean facing the horizontal midline minus the opposite mean. Repeat
at columns 50 pixels left and right and subtract their average. The
[CSV](images/level1/pilot.csv) gives top-down coordinates and DN values.
Controls share local structure and cannot establish independent noise.

## Larger study

Choose independent observing epochs before inspecting events. Balance
cameras and quadrants and retain both compact and extended cores in
predefined size strata. Record rejection counts and test isolation
sensitivity. Estimate the mean adjusted contrast by half within each
camera, weighting epochs equally and resampling whole epochs for intervals.
Require positive contrasts in both halves to support a reversal. Check
offset controls for directional bias. Examine edge distance within peak
and size strata only after verifying detector orientation. The pilot
confounds half with camera and epoch, so it cannot test CTI specifically.
