---
name: redshift-frontier-z14 preregistration
description: Pre-registered plan for Skydex hunt redshift-frontier-z14 (draft, nothing run yet)
---
# Pre-registration: is there any credible galaxy candidate beyond z = 14.44 in public JWST / Roman data?
Hunt: https://skydex.org/hunts.txt?id=redshift-frontier-z14 (requested by Rohan Naidu). Draft 17 Dec 2026 (~5 AM PT), NOTHING RUN YET. Rules below are frozen before any data is looked at; changes go in a dated amendment at the bottom, never an edit. Copies of the two earlier Skydex entries and the Skydex guides are in `prior/` next to this file.

## IDEA (plain words)
The most distant galaxy with a measured redshift is MoM-z14 at z = 14.44 (light that left it ~280 million years after the Big Bang; Naidu et al., arXiv:2505.11263). Beyond that, galaxies are found as "dropouts": they vanish in the bluer JWST filters because hydrogen in the young universe swallows all light bluer than a fixed wavelength (the Lyman break), which redshift stretches to ~1.9 micron at z = 14.44. Many objects fake this: dusty or line-bright galaxies at z ~ 4-7, very cold brown dwarfs in our own Galaxy, detector hot pixels, image edges, and one-off transients. Every z > 15 candidate that has been checked with a spectrum so far turned out to be one of those. So the honest job here is less "find one more dropout" and more "say which claimed candidates still stand after all public data is used, and search the area nobody has searched yet with tests that kill the known fakes".

## What is already done (do not repeat as a headline)
Skydex (both nulls, both shallower than the published work):
- jwst-38-fields-z14-frontier-null (Wolk, 15 Dec): 38 NIRCam fields, 1,690 arcmin2, depth m_UV <= ~28.0, main cut F200W-F277W >= 1.5 (probes z >~ 15.5; their own caveat: z 14.4-15.5 not cleanly covered); 80,367 DJA v4.4 NIRSpec spectra. Excluded COSMOS-3D and NEXUS (missing bands). 0 survivors.
- jwst-dja-roman-p1084-z14-frontier-null (SinatrasC, 16 Dec): 11 more DJA fields at m_UV <= 26.5 (35% complete at z = 15.5), Roman P1084 to F184 <= 25.2. 0 survivors. Note: at z > 14.44 Roman sees the galaxy only in F213, one band, so Roman alone cannot make a credible candidate.
Published (professional) work, used as the known-object list and as benchmarks:
- McLeod et al. 2026 (arXiv:2604.16666): >150 sightlines, >0.6 deg2, >70% deeper than 28.0 AB at 8 sigma. z > 14.5 candidates PAN-2345-4235-3022235 (z_phot 15.8) and PAN-0332-2754-2030538 (15.7). PAN-z14-1 (z_phot 15.0) has z_spec = 13.53.
- Castellano et al. 2025 (arXiv:2504.05893), ASTRODEEP 0.2 deg2: 9 F200W dropouts (CEERS_15937, CEERS_17384, JADES-GN_9538, COSMOS_31168/35731/76919/84213/107923/118438), most judged likely interlopers; UDS_56824 z_spec 6.56; A2744_27713 a transient.
- Perez-Gonzalez et al. 2025 (arXiv:2503.15594), MIDIS+NGDEEP, 5 sigma ~31.3-31.5: MIDIS-z17-1..6 and MIDIS-z25-1..3 (m ~ 29-31.8).
- Kokorev et al. (arXiv:2612.02562, Dec 2026), 58 VENUS fields: SJ0615-3584, z_phot ~14.6-14.9, lensed x25-50; no spectrum.
- Bullet-BD1/BD2 (arXiv:2604.23668): "z ~ 30" dropouts proved to be Y dwarfs by spectra and proper motion. "Capotauro" (claimed z ~ 32) likely a Y dwarf.
- Zhang, Broadhurst et al. (arXiv:2609.28257): spectra of the first 7 F200W dropouts all at z < 6.6; nothing confirmed beyond z = 14.5.
- Still to read before Stage 1 (part of the known list): JADES DR5 z > 8 candidates (arXiv:2601.15959), GLIMPSE z > 15 work, COSMOS-Web/COSMOS-3D z > 14 lists, any newer DJA NIRSpec release.
GAP: (a) no public, uniform re-test of the ~25 published z > 14.5 candidates against data taken AFTER their papers (new epochs, medium bands, MIRI, new spectra); (b) imaging made public after those papers' cut-offs, and the COSMOS-3D/NEXUS areas the Skydex nulls dropped; (c) the z = 14.44-15.5 window (break inside F200W) at depths fainter than 28.

## Track A (primary, cheap): status of every published z > 14.5 candidate
Sample (frozen at Stage 0, before any new data is opened): every object with a published best z_phot > 14.5 in the papers above plus the still-to-read list, and every Skydex entry, de-duplicated by position (0.3").
For each: query MAST for all public JWST data at that position taken after the discovery paper's data (or not used by it), and DJA's newest NIRSpec release. Tests, each answered pass / fail / unmeasured:
1. Proper motion between epochs >= 3 sigma (or > 20 mas/yr) -> Galactic (brown dwarf). Unmeasured if < 0.5 yr baseline.
2. Variability > 5 sigma in the same filter between epochs -> transient, not a galaxy.
3. Any band blueward of the claimed break (including new medium bands and HST) detected at >= 3 sigma in forced photometry -> fail.
4. MIRI F560W/F770W/F1000W detected at a level a z > 14.5 galaxy cannot reach (redder than the frozen SED grid allows) -> dusty low-z, fail.
5. NIRSpec spectrum: a confident lower redshift (two lines, or a break at a lower wavelength) -> fail; a break at the predicted wavelength and nothing blueward -> "supported".
6. Re-fit with the frozen template set (below) using all photometry: Delta chi2 >= 9 for z > 14.44 over the best low-z and best brown-dwarf fit.
Outcome per object: "still standing" (passes all measured tests, >= 2 measured), "weakened", "ruled out", or "not testable" (no new data). Nothing is upgraded beyond "candidate"; we never say confirmed.

## Track B (secondary, heavier): new area
Fields: public NIRCam imaging whose data were made public after 1 Apr 2026 (McLeod's set) or that the two Skydex nulls left out (COSMOS-3D with COSMOS-Web overlap, NEXUS, MINERVA medium-band, Cycle 4 pure parallels), with at least one band fully blueward of the break (F150W or bluer), F200W or F182M/F210M, and >= 2 of F277W/F356W/F444W. Exact list frozen at Stage 0 from a MAST query recorded with its date; footprint overlap with earlier work is computed and reported.
Photometry: DJA catalogues where they exist; otherwise our own SEP on the public i2d mosaics with empirical noise from 500 blank apertures. Same code for every field.
Selection (frozen): S/N >= 8 in at least two bands redward of the break; S/N < 2 in every band fully blueward (and blue stack < 2); z_best > 14.44 with Delta chi2 >= 9 against (i) the best z < 8 fit, including dusty + strong-line templates, and (ii) the best Sonora Elf Owl / ATMO2020 brown dwarf; FWHM in F356W/F444W at least the PSF (>= 0.105" / 0.115"); not within 2" of an edge, 3" of a bright star spike or a bright galaxy's halo; seen in each separate dither or epoch (Stage-2 cal check). Two windows reported separately: z 14.44-15.5 (break inside F200W / F182M-F210M) and z > 15.5 (F200W dropout).
Templates frozen: EAZY default + Larson blue high-z set; BAGPIPES low-z dusty with nebular lines; Sonora Elf Owl + ATMO2020 brown dwarfs.

## Controls (all run before the real candidate list is opened)
1. Blind benchmarks, same code: must recover MoM-z14, JADES-GS-z14-0 and JADES-GS-z14-1 as z > 13.5; must reject CEERS-93316 (z 4.9), UDS_56824 (z 6.56), Bullet-BD1/BD2 (Y dwarfs) and put PAN-z14-1 below 14.44 or "can't tell". Any benchmark failing -> stop; result is unmeasured, not a null.
2. Fakes: plant >= 2,000 mock z = 14.5-18 galaxies (MoM-z14-like SEDs, sizes 0.03-0.2", m = 27-30.5) into the real mosaics of every Track B field; completeness per magnitude and z bin with Wilson 95% range. Upper limits use measured completeness, never 100%.
3. Upside-down images: run detection and all gates on sign-inverted mosaics; count survivors (expected 0).
4. Known-low-z impostor rate: run the gates on every public DJA NIRSpec source with a confident z < 8 in the same fields; the number that pass as z > 14.44 is the measured interloper rate (Wilson range). If it is not ~0, any candidate is only an Unconfirmed signal.
5. Split-depth test: every candidate must be seen in two independent halves of the data (odd/even dithers or separate epochs).
Real and null data go through identical steps. Nothing is loosened after counts are seen.

## Prediction (written before looking)
Track A: most of the brighter published F200W dropouts (Castellano's COSMOS/CEERS set) come out "weakened" or "ruled out" where MIRI/medium-band/new spectra exist; the MIDIS ultra-faint ones and PAN candidates mostly "not testable"; SJ0615-3584 "not testable" or "still standing". Track B: 0 new credible candidates (expected count from the z ~ 15 luminosity function over ~0.1-0.3 deg2 of new area at <= 29 AB is well below 1). A new survivor, if any, is reported as an Unconfirmed signal, never named as a galaxy at z > 14.44.

## Known-catalogue checks before any submission
SIMBAD, NED, arXiv/ADS by coordinates (5") and every ID, DJA spectra tables, MAST, skydex.org/llms.txt re-read the same day. Say which source answered.

## Data access (checked 17 Dec, ~4:50 AM PT)
DJA pages and MAST API answer; the grizli S3 bucket refuses directory listing (files are fetched by name); STScI public S3 answers. If MAST or DJA is down, use the other copy (AWS open data / STScI S3) of the same release and say so.

## Cost and where it runs
Track A: ~25 positions, cutouts only, under an hour. Track B: mosaics of several GB per field and 2,000+ injections per field; many hours, needs Derek's when-to-run choice. Neither started.

## Submission
Track A table is worth submitting as an audit of published candidates (credit every paper's authors; wording "ruled out"/"still standing", no new claims about their objects beyond our tests). Track B only if a calibrated limit is clearly stronger than the two Skydex nulls or a candidate survives everything. Frontmatter `hunt: redshift-frontier-z14`. Needs Derek's go-ahead.

## Amendments
(none)

### Amendment 1 (17 Dec 2026, ~5:15 AM PT, before any Track A image cutout or Track B detection was looked at)
- Run order: Derek asked (via the coordinator) to run both tracks now.
- Known list frozen as trackA/frozen_list_v1_dedup.csv (32 candidates + 5 benchmarks: MoM-z14, JADES-GS-z14-0, JADES-GS-z14-1, CEERS-93316, Capotauro). JADES-511524 and PAN-0332-2754-2030538 are the same object (0.12"), counted once. Added: GLIMPSE 70467/72839 (arXiv:2411.13640) and 10 JADES DR5 z_a > 14.44 objects (arXiv:2601.15959). Bullet-BD1/2 left out (no coordinates found). Capotauro's proper motion is already published (arXiv:2608.07461, 37.6 mas/yr): used as a moving-object benchmark.
- Spectra: DJA NIRSpec table v4.4 read from its S3 copy (Zenodo refuses this network, "unusual traffic"). Spectral rules as frozen in the cell: blue window 0.75-1.75 um, red 2.2-5.0 um; FAIL if blue S/N >= 5 or >= 2 emission lines (S/N >= 5) fit one z < 8; SUPPORTED if blue S/N < 2, red S/N >= 5, break fit z > 14.44; else inconclusive. NOTE: benchmarks and candidates were run in the same cell (not benchmarks first); no rule was changed after seeing results. The MoM-z14 DJA spectrum (CAPERS) only covers > 3.5 um, so it cannot test the blue side: that is missing data, not a failed benchmark.
- SIMBAD (CDS and Harvard mirror) did not answer at 4:45 AM PT; NED answered. Known-object checks before any submission must retry SIMBAD.
- Images: stage-3 i2d cutouts read by range requests from the STScI public S3 copy (stpubdata). Photometry: r = 0.15" (NIRCam) / 0.35" (MIRI) apertures, empirical noise from up to 300 source-free random apertures in a 12" cutout, plus 8 blank "null" apertures 3" away per image.
- Track B templates: EAZY/BAGPIPES/Sonora template downloads depend on Zenodo, which is blocked here. Replacement (my pick, fixed now): high-z model = power law (beta -3 to -1) with zero flux blueward of Lyman-alpha; low-z model = power law with a Balmer/4000 A break of free strength (0-3 mag) at z 0.5-8 plus a free strong-line boost in one LW band (up to 1 mag); brown dwarf screen = point-like AND F356W-F444W > 0.8 or F277W-F356W > 0.8. Delta chi2 >= 9 still required. Castellano-style colour sanity cuts also applied: -0.4 < F277W-F356W < 0.4 and F356W-F444W < 0.5 where those bands exist.
- Track B fields (frozen v1, trackB/candidate_fields_v1.csv): public since 1 Apr 2026, >= 1500 s per filter, a blue band + F200W/F182M/F210M + >= 2 LW bands, |b| >= 20 deg, not a star field or nearby galaxy, and not already searched (VENUS clusters except RXCJ0949+1707 left out because Kokorev+ searched 58 VENUS fields; UDS/GOODS-S new epochs left out as already-searched sky). Fields: Abell 1689 (GO-5782 + VENUS), QSO J1342+0928 (GO-5911), GO-6796 field, GRB 250314A (GO-9296), J1504+6252 (GO-12761), RXCJ0949+1707 (VENUS).

### Amendment 2 (17 Dec 2026, ~5:10 AM PT, after Track A measurements, before Track B results)
Changes made AFTER seeing Track A numbers, listed so nobody mistakes them for pre-registered rules:
- Blue-band photometry: the benchmark JADES-GS-z14-0 (spectroscopic z 14.32) shows 5.1 sigma "blue light" in F162M in our 0.15" forced aperture, almost certainly from its known close neighbour. So blue photometry alone can only WEAKEN a candidate (3-5 sigma), never rule it out. No candidate was ruled out by photometry alone. Chance rate: 0 of 171 per-filter blue stacks reached -3 sigma (noise-only rate under 3/171).
- Variability: all 4 flags (>5 sigma between epochs) were checked by eye: image-to-image position (WCS) offsets between programs, a bright galaxy halo, and one unexplained blob in a shallow 2026 image (JADES-1256258, F444W). The simple test is not reliable here, so variability is UNMEASURED for every object (not a pass).
- Proper motion: relative alignment on bright neighbours. Measured only with >=3 epochs, >=0.5 yr and error < 20 mas/yr. The moving benchmark Capotauro (published 37.6 mas/yr) is too faint to centroid in single images, so our motion test is NOT validated on a known mover; motion limits are reported but are weak evidence.
- MIRI: counted as measured only if a ratio-5 dusty interloper would show at 3 sigma; only CEERS-93316 qualifies. No candidate has deep enough MIRI.
- Spectra for JADES-1171483 (GO-7729) and JADES-184202 (GO-9016) exist at MAST but stay private until 2027: unmeasured.
- Outcome labels: "still standing" = passed >= 2 measured tests (blue + motion here; weak tests). Status table: trackA_status.csv.

### Amendment 3 (17 Dec 2026, ~5:55 AM PT): Track B stopped at the benchmark gate
- v1 search code (detect on one image, keep S/N >= 8) found none of the three real z ~ 14 benchmarks (MoM-z14, GS-z14-0, GS-z14-1): too faint in a single image.
- v2 (detect on every long-wavelength image, merge, keep S/N >= 5; fakes planted in every image's pixels) found MoM-z14 and GS-z14-0. But MoM-z14 passed gates 1-5 and then failed the colour-fit test (Delta chi2 = 0.8, needs 9): the frozen low-z model (free Balmer break up to 3 mag + one boosted band) can mimic any faint dropout. GS-z14-0 failed the blue-light gate (blue S/N 2.2, stack 2.7) from its known neighbour 0.4" away.
- Per the frozen control rule ("any benchmark failing -> stop; result is unmeasured, not a null"), Track B is UNMEASURED. No field was searched, no limit is claimed. Not tuned further: loosening the low-z model or the blue gate after seeing the benchmarks would be tuning on them.
- What a proper Track B needs: priors on break strength (as published searches use), neighbour subtraction (model fitting, not apertures), and tiled processing of full mosaics (memory). Several hours of compute; needs a new go.
- (7:05 AM PT) Correction: JADES-107441 moved from "still standing" to "weakened". Its apparent motion 31 +/- 18 mas/yr is above the frozen 20 mas/yr line; my code had added a 2-sigma requirement that the plan never stated. Final Track A count: 3 ruled out, 5 weakened, 2 still standing, 22 not testable.
