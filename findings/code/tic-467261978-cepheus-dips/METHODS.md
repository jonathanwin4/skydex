# TIC 467261978 in Cepheus

## What to reproduce

From this directory run `python3 verify.py` with NumPy installed. It recomputes the ZTF tests and graph from relative measurements, recounts the TESS events, and checks the Gaia pairs against the visit ratios. See GAIA.md and TESS.md for separate retrieval and detector-level calculations. Those analyses used archived public measurements. New downloads may have different processing. The check starts with the selected target. It does not replay a survey-wide search.

## How the target was selected

The search used ZTF DR24 [field 829](https://irsa.ipac.caltech.edu/data/ZTF/lc/lc_dr24/0/field000829/), CCD 8, quadrant 4. Of 47,021 r light curves, 11,953 had at least 550 epochs, at least 500 valid measurements and a median magnitude of 19.4 or brighter. The first search ranked Fourier peaks between 0.55 and 26 cycles per day, masking integer solar and sidereal harmonics. A score threshold and a 3 arcsecond VSX exclusion left 488 r predictions. They were fixed before examining g. Among 482 matches, 37 survived the g test of phase agreement within 0.12 cycle and a positive coefficient exceeding five night-grouped standard errors. Four candidates went on to TESS tests. These counts describe selection and are not an estimate of the error rate.

The initial r frequency here was 2.38135124 cycles per day. The refined clock uses TESS and places even minimum zero at HMJD UTC 59000.19413089 with spacing 0.4199259637661 day. Extra digits allow exact replay. The tests presented here are retrospective. In particular, using this clock on TESS again is a consistency check. Gaia cuts were developed after the optical discovery. No full-search significance is claimed.

## ZTF photometry

Download the [IRSA cone CSV](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE+307.797533+60.596404+0.0028&FORMAT=csv) as cone.csv and run `python3 ztf.py cone.csv rebuilt` with a new directory name for the output. Without arguments the script uses ztf_relative.csv. The input is public ZTF DR24 from the Zwicky Transient Facility at Palomar, processed by IPAC and served by the NASA/IPAC Infrared Science Archive. A changing default release can affect the cone results.

The r and g object IDs are 829208400014259 and 829108400008578. Comparison IDs are 829208400014231 and 829108400008570 about 7.8 arcseconds away. Keep times before HMJD 60952 with zero catflags and positive error below 0.2 mag. The target series must also lie within 0.55 mag of its median. Each value dm is a magnitude offset from its object's median. Subtract the median at absolute phase 0.15–0.40 from that inside 0.035. The target changes by +0.1411 and +0.1225 mag. On matched frames the comparison changes by −0.0017 and +0.0001 mag. These magnitudes refer to the blended images. In the graph each point is the median within 0.02 dip cycle over a two-dip fold.

A local five-harmonic unweighted fit in r and g gives 0.41992543 and 0.41992588 day. The respective residual RMS values are 18.4 and 24.5 millimag versus 36.5 and 38.0 for the best of the six tested aliases at offsets ±1, ±1.002738 and ±2 cycles per day. This is a local check. More complex variable signals remain possible.

Take the nearest exposure per event inside 0.035 cycle. Match odd and even events greedily by signed phase difference, never using an event twice and requiring a difference of at most five minutes. The odd sample is fainter in 19/20 r and 17/20 g comparisons. Median differences are 0.0406 and 0.0293 mag. Requiring events within 120 integer days gives 7/8 and 8/9. Shifting by +0.25 cycle gives 11/19 and 11/17 without the date restriction. The asymmetry need not be constant over time. The filters can sample the same nights. These counts do not establish the orbital period.

## ZTF position

Measure the separation relative to the comparison on each common frame along the Gaia axis at position angle 98.15459 degrees and perpendicular to it, in milliarcseconds. Pair the closest core point per night with an outside observation within 100 days, greedily minimizing the sum of squared differences in airmass divided by 0.05 and time divided by 50 days, each scaled before squaring. Use each night once per band and test. Night is the integer part of MJD plus 0.5. A negative along-axis change points toward the brighter western peak.

In r, 50/52 shifts favor the bright side during dimming and the median is −40.2 mas. In g the corresponding values are 41/45 and −33.8 mas. Moving the windows by +0.25 cycle while excluding true absolute phases below 0.12 gives 31/58 and 27/49. Seeing, color refraction and blended centroids could bias the measurements. The independent Gaia window test directly checks which side weakens.

## Prior records and interpretation

The close pair is already in [ESA Gaia DR4](https://gea.esac.esa.int/archive/). The fixed-pair solution gives 336.8 milliarcseconds separation. The brighter component has a short-timescale entry at 40.06378555 cycles per day. [Mowlavi et al. (2021), table D.1](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/A%2BA/648/A44) includes Gaia DR2 2194724616065239936 with G amplitude proxy 0.089790. The table supplies no dip spacing. The blended position also matches Gaia DR3 2194724616066233472. Cross-identifiers describe this field and do not uniquely identify the variable star.

The proposed contribution is the recurring dip sequence together with evidence favoring the eastern side. Searches by position, identifiers and period are incomplete, particularly for machine-generated period lists and unpublished work. A close eclipsing system on that side is one explanation. Additional unresolved light sources and other forms of variability remain possible. High-resolution time series covering both kinds of minimum and adjacent baseline would test the interpretation.
