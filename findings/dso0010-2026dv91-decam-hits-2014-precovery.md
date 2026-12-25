---
id: dso0010-2026dv91-decam-hits-2014-precovery
name: 2026 DV91 (DSO0010)
short_description: Precovery of Rubin's 2026 DV91 in DECam images of March 2014, 12 years before its discovery
claim: 'Precovery of the Rubin trans-Neptunian object 2026 DV91: 7 single DECam exposures on 3 nights (2014-03-01, 03-02 and 03-03). We found it independently as DSO0010 and sent the rows to the MPC on 2026-12-18; Rubin''s rows reached the MPC first (submission ...0000CQ5E, about 2026-12-16), so discovery credit is Rubin''s. A joint fit of our rows with Rubin''s 2026 rows gives a 46.4 au, e 0.13, i 12.3 deg.'
claim_type: precovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Kuiper belt
- Astrometry
- Precovery
moving: true
discoverer: Rubin Observatory (LSST), discoverer of 2026 DV91; precovery measured by F. Liao, with Claude (Anthropic)
discovered_date: '2026-12-23'
viewer: solar-orbit
coords:
  ra_deg: 170.848053
  dec_deg: 2.396092
  epoch_mjd: 56717.10367
identifiers:
- DSO0010 (MPC trkSub)
summary_rows:
- label: orbit
  value: a 46.36 au, e 0.134, i 12.34 deg
  dim: our fit to our 7 DECam rows plus 16 Rubin X05 rows from the MPC; arc 12.4 yr; for display
- label: size
  value: H_V about 7.3
  dim: from our g magnitudes at the fitted distance (my estimate)
- label: positions
  value: 7 single exposures on 3 nights, sent to the MPC
  dim: 2014-03-01, 03-02 and 03-03
- label: credit
  value: reported first by others
  dim: see claim
viewer_data:
  export_pill: 2026 DV91 (DSO0010) · precovery · credited
  el:
    a: 46.3616
    e: 0.13373
    i: 12.3412
    node: 176.7674
    peri: 18.244
    M0: 341.1123
    n: 0.00312224
    epoch: 2456717.60448
  obs_jd:
  - 2456717.60448
  - 2456717.7097
  - 2456717.80458
  - 2456718.69026
  - 2456718.87664
  - 2456719.58771
  - 2456719.67949
  - 2461095.80498
  - 2461101.8737
  - 2461109.72992
  - 2461136.64489
  - 2461141.72625
  - 2461162.6573
  - 2461180.61974
  - 2461191.4943
  - 2461220.4856
  - 2461220.53026
  - 2461221.47301
  - 2461222.46146
  - 2461222.47514
  - 2461222.48173
  - 2461222.5117
  - 2461228.51212
reproduce:
  command: null
  files:
  - path: findings/code/dso0010-2026dv91-decam-hits-2014-precovery/hits2014_batch_submit.psv
    label: ADES PSV exactly as uploaded to the MPC (HiTS batch DSO0008, 0009, 0010, 0012, 0013; this object is trkSub DSO0010)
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
  result: Rubin Observatory (LSST), discoverer of 2026 DV91; precovery measured by F. Liao, with Claude (Anthropic)
reported_to: MPC, submission 2026-12-18T10:53:03.721_0000CQbH by F. Liao
---

## Plain-language summary
Rubin Observatory found 2026 DV91 in 2026. We found the same object, without knowing that, in DECam images taken in March 2014, twelve years earlier.

## Introduction
HiTS took long sequences of the same fields on consecutive nights in 2014. 2026 DV91 shows up there as a short straight track each night.

## Methods
We searched archival DECam sequences for faint movers: on each CCD we kept sources missing from the same spot in exposures taken 1.5 hours or more away, linked them at trans-Neptunian rates, and measured every position on the single exposure against Gaia DR3. An independent red team remeasured the object from the pixels before the upload. Only afterwards did identity checks against MPC observations, published catalogues and Skydex show who had reported it first.

## Results
DSO0010: 7 positions on 3 nights (2014-03-01, 03-02 and 03-03). Joined to Rubin's 2026 rows from the MPC, the fit has chi2 24.4 for 46 residuals over a 12.4-year arc (a 46.36 au, e 0.134, i 12.34 deg).

## Discussion
Rubin reported this object to the MPC before our upload (their rows are in submission ...0000CQ5E, about 2026-12-16; ours 2026-12-18T10:53:03.721_0000CQbH), so our rows count as a precovery. Credit for the discovery is Rubin's.

## Corrections
