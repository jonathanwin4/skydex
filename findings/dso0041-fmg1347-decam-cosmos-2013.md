---
id: dso0041-fmg1347-decam-cosmos-2013
name: DSO0041 (= Giorgi FMG1347)
short_description: Kuiper belt object in DECam COSMOS images of February 2013; published first by Giorgi as FMG1347
claim: 'Independent detection of Giorgi''s FMG1347 (Zenodo 10.5281/zenodo.25157200, 2026-12-13), which he lists as the first orbit for MPC isolated tracklets of another reporter (including H445803): 36 single DECam exposures on 4 nights, 2013-02-10 to 02-13, in the COSMOS field; orbit open from these rows alone (bound orbits 43 to 63 au, H_V 6.4 to 8.1). Sent to the MPC on 2026-12-19 before we knew of the prior reports.'
claim_type: recovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
- Precovery
moving: true
discoverer: F. M. Giorgi (FMG1347, Zenodo 10.5281/zenodo.25157200, 2026-12-13) and the reporter of MPC isolated tracklet H445803 came first; independent measurement by F. Liao, with Claude (Anthropic)
discovered_date: '2026-12-23'
viewer: solar-orbit
coords:
  ra_deg: 150.322223
  dec_deg: 1.884597
  epoch_mjd: 56333.19149
identifiers:
- DSO0041 (MPC trkSub)
summary_rows:
- label: orbit
  value: orbit open (bound orbits 43-63 au)
  dim: near-circular example shown, fit to the uploaded rows with a soft prior on e, for display only
- label: size
  value: H_V about 7.7 (6.4 to 8.1)
  dim: about 85-190 km at 47 au for albedo 0.20-0.04 (my estimate)
- label: positions
  value: 36 single exposures on 4 nights, sent to the MPC
  dim: 2013-02-10 to 2013-02-13
- label: credit
  value: reported first by others
  dim: see claim
viewer_data:
  export_pill: DSO0041 (= Giorgi FMG1347) · precovery · credited
  el:
    a: 46.445
    e: 0.00317
    i: 10.8761
    node: 210.9563
    peri: 118.4075
    M0: 181.702
    n: 0.00311384
    epoch: 2456333.6923
  obs_jd:
  - 2456333.6923
  - 2456333.7161
  - 2456333.74548
  - 2456334.59179
  - 2456334.59906
  - 2456334.6163
  - 2456334.63086
  - 2456334.63813
  - 2456334.64539
  - 2456334.85007
  - 2456334.86464
  - 2456335.59886
  - 2456335.60613
  - 2456335.6134
  - 2456335.62068
  - 2456335.62795
  - 2456335.63523
  - 2456335.64252
  - 2456335.64979
  - 2456335.65707
  - 2456335.83324
  - 2456335.84051
  - 2456335.84779
  - 2456335.85508
  - 2456335.86236
  - 2456335.86963
  - 2456336.5909
  - 2456336.60545
  - 2456336.61272
  - 2456336.62
  - 2456336.62729
  - 2456336.82746
  - 2456336.83475
  - 2456336.84202
  - 2456336.84928
  - 2456336.86382
reproduce:
  command: null
  files:
  - path: findings/code/dso0041-fmg1347-decam-cosmos-2013/candidate41_submit.psv
    label: ADES PSV exactly as uploaded to the MPC (trkSub DSO0041)
  repo: null
  data_inputs: NOIRLab DECam single exposures (Legacy Surveys DR11 / Astro Data Archive), Subaru HSC PDR3 where noted; Gaia DR3
credit:
  observed_by: DECam programme 2013A-0351 (COSMOS field) at CTIO (NOIRLab)
  measured_by: F. Liao, with Claude (Anthropic)
  found_by: F. Liao, with Claude (Anthropic), independently; see claim for earlier reports
data:
  survey: DECam (W84)
  release: public archives
  usage_rules: Public archival data
known_check:
  date: '2026-12-23'
  sources:
  - MPC observations (get-obs) and Distant.txt
  - MPC isolated tracklet file
  - Giorgi 2026 catalogue (Zenodo 10.5281/zenodo.25157200)
  - Cerati GCT catalogue
  - Skydex main and open pull requests
  result: F. M. Giorgi (FMG1347, Zenodo 10.5281/zenodo.25157200, 2026-12-13) and the reporter of MPC isolated tracklet H445803 came first; independent measurement by F. Liao, with Claude (Anthropic)
reported_to: MPC, submission 2026-12-19T10:15:48.546_0000CQvq by F. Liao
---

## Plain-language summary
A Kuiper belt object about 47 au away, seen on four nights of 2013 in deep DECam images of the COSMOS field. Others reported it first; we found it on our own.

## Introduction
COSMOS was observed with long DECam sequences in February 2013; these nights are not in the Legacy Surveys image set and came from the NOIRLab archive.

## Methods
We searched archival DECam sequences for faint movers: on each CCD we kept sources missing from the same spot in exposures taken 1.5 hours or more away, linked them at trans-Neptunian rates, and measured every position on the single exposure against Gaia DR3. An independent red team remeasured the object from the pixels before the upload. Only afterwards did identity checks against MPC observations, published catalogues and Skydex show who had reported it first.

## Results
36 positions on 4 nights (2013-02-10 to 02-13), median r 24.14, i 23.85, z 23.61, moving 2.8 arcsec/h. With a 3.2-day arc, bound orbits exist only from 43 to 63 au; the near-circular example in the viewer has a 46.4 au, i 10.9 deg.

## Discussion
Giorgi's catalogue (2026-12-13) gives this object, FMG1347, as the first orbit for isolated tracklets that another observer had sent to the MPC (including H445803), so credit for finding it belongs to them. Our rows went to the MPC on 2026-12-19 (2026-12-19T10:15:48.546_0000CQvq).

## Corrections
