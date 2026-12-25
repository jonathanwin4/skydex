# A two-fen correction to Li Liang’s reconstruction of the Seoul daylight table

Joshua Wicoff · Open Inquiry · 22 December 2026 · Research note v1.0
https://joshuawicoff.com/seoul-daylight/

## Reproduce the calculation

Extract the ZIP, then run `python3 check.py` in this directory. Python 3.9 or later, standard library only. No network or installation needed. Runtime is normally under a second. All comparisons use exact fractions and integers with no error tolerance. A mismatch with the reported results raises an exception. The script tests agreement with the readings. It does not authenticate their historical transmission.

Read steps.csv as UTF-8. Supply the du column as text to preserve the last argument 91.31. The first 91 rows start whole-du intervals, from 0 through 90. Row 91 starts the partial interval. The final row has no outgoing change. A du is an angular unit. The six measurement columns are integers in hundredths of a time fen (10,000 fen per day). For example, 826 means 8.26 fen. The image keys are identifiers. Keep leading zeros.

- beijing and beijing_step give the short half-length and outgoing change at the stated argument. level_image and step_image locate them separately in Goryeosa 51, Korean History Database, ecliptic table, images 1071–1112. The empty marker after the last level is represented by a blank. Text https://db.history.go.kr/goryeo/itemLevelKrList.do?parentId=kr_051_0010_0010_0060&types=o and viewer https://db.history.go.kr/common/imageViewer.do?levelId=kr_051_0010_0010_0060&begin=kr_051_1070
- cumulative67 and step67 give cumulative change and outgoing change in Gyosik chubobeop, Kyujanggak, Seoul National University, GK00067_00. key67 locates each entry in images 039b–044b. The empty mark at the origin counts as zero cumulative change. https://kyudb.snu.ac.kr/book/view.do?book_cd=GK00067_00
- seoul894 and step894 give the short half-length and outgoing change in Chiljeongsan naepyeon, Kyujanggak GK00894_00, vol. 2. key894 locates the outgoing change on images 030b–043a. At 5, 16, 27, 38, 49, 60, 71 and 82 the row begins on the preceding image. https://kyudb.snu.ac.kr/book/view.do?book_cd=GK00894_00
- table8-check.csv gives only the 19 nonzero numerical outputs for comparison, in decimal fen, in Li Liang (2021), Table 8, printed p. 281. https://doi.org/10.1484/M.PALS-EB.5.127700 . Numerical inputs and locators were transcribed and checked with AI assistance in December 2026. The historical books may share a source. These are selected readings of named copies, not a composite edition. Image viewers may require scripts, and access can vary. No page images or modern article text are included.
- For the Korean cumulative scale see Hahn Young-Ho and Lee Eun-Hee, Dongbang Hakji 159 (2012), pp. 239–290, Table 4, p. 267. https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART001701755

## Expected results

Nearest rounding to a hundredth of a fen, ties up, gives 8/91 for 541.5 divided by 592.04 and 91/91 for 543.50 divided by 592.04. Truncating corrected increments gives 55/91. Rounding the scaled cumulative displacements directly gives 27/91 at positions 1 through 91. The old factor reproduces the 19 nonzero five-place recomputations, including the partial step. The new scale gives 2.56 for that step, against 2.57 in the books. The mean deviation quoted in the chapter is outside this replication.

For each positive Beijing step d and Seoul step s in integer hundredths, a multiplier r reproduces s whenever (2s − 1)/(2d) ≤ r < (2s + 1)/(2d). Intersecting these 91 intervals gives [347/378, 1131/1232). Even 0.918 works. The endpoints motivate the corrected ratio without fitting the interior. They do not identify a unique historical algorithm.

## Credit and reuse

Joshua Wicoff directed the research. OpenAI ChatGPT agents located and read sources, developed and checked the analysis, wrote the code and prepared the release. Original documentation and compilation are shared under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Source institutions and authors retain their respective rights. No claim is made over underlying facts. See LICENSE.txt for the code.
