---
id: dso0009-2026df92-decam-hits-2014-precovery
name: 2026 DF92 (DSO0009)
short_description: Precovery of Rubin's 2026 DF92 in DECam images of March 2014, 12 years before its discovery
claim: 'Precovery of the Rubin trans-Neptunian object 2026 DF92: 8 single DECam exposures on 3 nights (2014-03-01, 03-02 and 03-03). We found it independently as DSO0009 and sent the rows to the MPC on 2026-12-18; Rubin''s rows reached the MPC first (submission ...0000CQ5E, about 2026-12-16), so discovery credit is Rubin''s. A joint fit of our rows with Rubin''s 2026 rows gives a 42.2 au, e 0.03, i 6.9 deg.'
claim_type: precovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
- Precovery
moving: true
discoverer: Rubin Observatory (LSST), discoverer of 2026 DF92; precovery measured by F. Liao, with Claude (Anthropic)
discovered_date: '2026-12-23'
viewer: solar-orbit
coords:
  ra_deg: 168.604349
  dec_deg: -1.337662
  epoch_mjd: 56717.09176
identifiers:
- DSO0009 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 42.16 au, e 0.030, i 6.94 deg
  dim: our fit to our 8 DECam rows plus 7 Rubin X05 rows from the MPC; arc 12.1 yr; for display
- label: size
  value: H_V about 7.3
  dim: from our g magnitudes at the fitted distance (my estimate)
- label: positions
  value: 8 single exposures on 3 nights, sent to the MPC
  dim: 2014-03-01, 03-02 and 03-03
- label: credit
  value: reported first by others
  dim: see claim
viewer_data:
  export_pill: 2026 DF92 (DSO0009) · precovery · credited
  el:
    a: 42.1594
    e: 0.03038
    i: 6.9394
    node: 223.5658
    peri: 225.0275
    M0: 77.6004
    n: 0.0036005
    epoch: 2456717.59256
  obs_jd:
  - 2456717.59256
  - 2456717.69776
  - 2456718.76979
  - 2456718.86567
  - 2456718.88762
  - 2456719.57677
  - 2456719.6685
  - 2456719.76881
  - 2461095.78275
  - 2461098.88789
  - 2461108.77693
  - 2461137.81859
  - 2461151.69089
  - 2461152.62754
  - 2461154.651
reproduce:
  command: null
  files:
  - path: findings/code/dso0009-2026df92-decam-hits-2014-precovery/hits2014_batch_submit.psv
    label: ADES PSV exactly as uploaded to the MPC (HiTS batch DSO0008, 0009, 0010, 0012, 0013; this object is trkSub DSO0009)
  repo: null
  data_inputs: NOIRLab DECam single exposures (Legacy Surveys DR11 / Astro Data Archive), Subaru HSC PDR3 where noted; Gaia DR3
credit:
  observed_by: DECam programme 2014A-0608 (HiTS) at CTIO (NOIRLab)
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
  result: Rubin Observatory (LSST), discoverer of 2026 DF92; precovery measured by F. Liao, with Claude (Anthropic)
reported_to: MPC, submission 2026-12-18T10:53:03.721_0000CQbH by F. Liao
---

## Plain-language summary
Rubin Observatory found 2026 DF92 in 2026. We found the same object, without knowing that, in DECam images taken in March 2014, twelve years earlier.

## Introduction
HiTS took long sequences of the same fields on consecutive nights in 2014. 2026 DF92 shows up there as a short straight track each night.

## Methods
We searched archival DECam sequences for faint movers: on each CCD we kept sources missing from the same spot in exposures taken 1.5 hours or more away, linked them at trans-Neptunian rates, and measured every position on the single exposure against Gaia DR3. An independent red team remeasured the object from the pixels before the upload. Only afterwards did identity checks against MPC observations, published catalogues and Skydex show who had reported it first.

## Results
DSO0009: 8 positions on 3 nights (2014-03-01, 03-02 and 03-03). Joined to Rubin's 2026 rows from the MPC, the fit has chi2 16.1 for 30 residuals over a 12.1-year arc (a 42.16 au, e 0.030, i 6.94 deg).

## Discussion
Rubin reported this object to the MPC before our upload (their rows are in submission ...0000CQ5E, about 2026-12-16; ours 2026-12-18T10:53:03.721_0000CQbH), so our rows count as a precovery. Credit for the discovery is Rubin's.

## Corrections
