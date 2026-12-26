---
id: tic-187516123-stripped-giant-eclipse
name: TIC 187516123
short_description: "An orange giant fully hides its hot partner every 50 days, and the giant is the lighter of the two"
claim: "TIC 187516123 (Gaia DR3 3058138794907540480, G 13.5) is the true host of the 50.09 d eclipses that ASAS-SN lists 8 arcsec away (ASASSN-V J072207.51-060402.8, blended with a neighbour). Resolved ZTF and Gaia DR4 data show total eclipses: a cool giant hides a hotter star for about 29 hours. In 46 Gaia DR4 visit spectra the giant swings by 75-80 km/s on the eclipse clock, which gives a mass function of 2.2-2.6 Suns, so the hot star must be the heavier one although the giant is the more evolved: a candidate post-mass-transfer system."
claim_type: archival candidate
kind: post-mass-transfer-eclipsing-binary-candidate
uat:
- Eclipsing binary stars
- Algol variable stars
- Red giant stars
- Stellar mass loss
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: findings/assets/tic-187516123-stripped-giant-eclipse/cutout.webp
  cutout_label: "Pan-STARRS i, r, g (N up, E left); the star is at the centre, a similar star lies 8 arcsec away"
  fov_arcsec: 90
  survey: panstarrs
  figure: findings/assets/tic-187516123-stripped-giant-eclipse/figure.webp
  figure_caption: "ZTF, Gaia and TESS brightness folded on 50.0931 days, with the two-star eclipse model."
coords:
  ra_deg: 110.530380
  dec_deg: -6.069539
  epoch_mjd: 57936.375
identifiers:
- TIC 187516123
- Gaia DR3 3058138794907540480
- Gaia DR4 3058138794907540480
- ASASSN-V J072207.51-060402.8
- 2MASS J07220728-0604103
summary_rows:
- label: Period
  value: "50.0931 ± 0.0003 d"
  dim: "an independent fit gave 50.0924 ± 0.0003 d"
- label: Light lost in total eclipse
  value: "82% (ZTF g), 63% (Gaia G), 59% (ZTF r)"
  dim: "flat floor for about 29 h; whole eclipse about 48-50 h"
- label: Second eclipse
  value: "1.3% in TESS sector 7, at phase 0.500"
  dim: "orbit close to circular"
- label: Swing of the giant
  value: "75-80 km/s (± 4 to 6)"
  dim: "46 Gaia DR4 visit spectra; two independent fits"
- label: Mass function
  value: "2.2-2.6 Suns"
  dim: "so the hot star is the heavier one"
- label: Giant's mass
  value: "not measured; about 0.2-2 Suns"
  dim: "best joint estimate 0.6, depends on Gaia's parallax correction"
- label: Next mid-eclipse
  value: "24 January 2027, 19:36-19:44 UTC (± 15 min)"
  dim: "then 15 March 2027, about 21:55 UTC"
viewer_data:
  plot:
    mode: scatter
    title: "TIC 187516123 around its total eclipse, folded on 50.0931 days"
    x_label: Days from mid-eclipse
    y_label: Brightness (1 = usual)
    series:
    - label: ZTF g (green)
      color: '#2e8b57'
      style: points
      points:
      - [-2.496, 0.998]
      - [-2.474, 0.996]
      - [-2.409, 0.990]
      - [-2.233, 0.988]
      - [-2.216, 0.978]
      - [-2.153, 1.006]
      - [-2.088, 1.007]
      - [-1.776, 0.997]
      - [-1.752, 0.983]
      - [-1.382, 0.999]
      - [-1.381, 0.996]
      - [-1.183, 1.002]
      - [-1.017, 0.959]
      - [-0.848, 0.706]
      - [-0.714, 0.467]
      - [-0.663, 0.354]
      - [-0.640, 0.208]
      - [-0.475, 0.175]
      - [-0.449, 0.178]
      - [-0.354, 0.180]
      - [-0.281, 0.179]
      - [-0.174, 0.187]
      - [0.071, 0.181]
      - [0.179, 0.182]
      - [0.307, 0.178]
      - [0.596, 0.182]
      - [0.597, 0.176]
      - [0.746, 0.451]
      - [0.758, 0.441]
      - [0.940, 0.897]
      - [1.272, 1.009]
      - [1.286, 0.976]
      - [1.490, 0.998]
      - [1.594, 0.999]
      - [1.618, 0.988]
      - [1.638, 0.992]
      - [1.722, 1.004]
      - [1.903, 1.004]
      - [1.966, 0.981]
      - [2.154, 1.001]
      - [2.163, 0.996]
      - [2.354, 0.995]
      - [2.543, 0.995]
      - [2.557, 0.998]
      - [2.569, 0.972]
    - label: ZTF r (red)
      color: '#c0392b'
      style: points
      points:
      - [-2.473, 0.985]
      - [-2.433, 0.988]
      - [-2.408, 0.980]
      - [-2.367, 0.988]
      - [-2.229, 0.986]
      - [-2.188, 1.002]
      - [-2.142, 0.975]
      - [-1.919, 0.997]
      - [-1.918, 0.985]
      - [-1.824, 0.993]
      - [-1.822, 0.988]
      - [-1.822, 0.999]
      - [-1.729, 0.987]
      - [-1.625, 0.987]
      - [-1.444, 0.993]
      - [-1.443, 0.991]
      - [-1.374, 0.986]
      - [-1.109, 0.988]
      - [-1.061, 1.005]
      - [-0.914, 0.899]
      - [-0.748, 0.682]
      - [-0.662, 0.480]
      - [-0.580, 0.428]
      - [-0.536, 0.402]
      - [-0.438, 0.403]
      - [-0.322, 0.413]
      - [0.012, 0.405]
      - [0.060, 0.404]
      - [0.204, 0.407]
      - [0.287, 0.405]
      - [0.376, 0.402]
      - [0.568, 0.398]
      - [0.569, 0.400]
      - [0.792, 0.654]
      - [0.877, 0.835]
      - [0.967, 0.938]
      - [1.228, 1.003]
      - [1.298, 0.995]
      - [1.315, 0.985]
      - [1.374, 0.985]
      - [1.587, 0.983]
      - [1.588, 0.985]
      - [1.616, 1.002]
      - [1.647, 0.989]
      - [1.681, 0.991]
      - [1.792, 0.989]
      - [2.096, 0.991]
      - [2.337, 0.991]
      - [2.377, 0.973]
      - [2.597, 0.999]
      - [2.598, 0.976]
    - label: Gaia G
      color: '#2e6db4'
      style: points
      points:
      - [-1.474, 0.988]
      - [-1.400, 0.987]
      - [-1.224, 0.987]
      - [-0.591, 0.386]
      - [-0.516, 0.397]
      - [-0.298, 0.365]
      - [-0.048, 0.362]
      - [0.027, 0.361]
      - [0.203, 0.366]
      - [0.277, 0.365]
      - [0.453, 0.366]
      - [0.527, 0.366]
      - [0.777, 0.513]
---

## Plain-language summary
About 14,000 light-years away, an orange giant star passes in front of a smaller, hotter star every 50 days and hides it completely for more than a day. Faint Gaia spectra show how fast the giant moves, and that speed says the hot star is the heavier one. In a pair born together the heavier star should age first, so the giant has probably handed much of its gas to its partner.

## Introduction
Long-period pairs in which the giant is lighter than its unevolved partner are the aftermath of mass transfer. Total eclipses make this one unusually measurable. ASAS-SN already lists a 50.090 d eclipsing binary (type EA, 0.34 mag deep in V) at the position of a similar star 8 arcsec away; its pixels blend the two. We found no earlier report of which star is eclipsed, of the total eclipse, or of the masses.

## Methods
The star came out of a search of Gaia DR4 for stars that fade (174 candidates looked at). We folded ZTF g and r (SNAD copy), Gaia DR4 epoch photometry and TESS sectors 7, 87 and 111, fitted two limb-darkened spheres on a circular orbit, and fitted the Gaia DR4 visit spectra (S/N 1-3 each) together with K-giant and B-star templates on the eclipse clock.

## Results
| Test | Result |
|---|---|
| Half or double the period | far worse; odd and even eclipses match |
| Eclipse on the neighbour 8 arcsec away (the ASAS-SN position) | no: ZTF and Gaia resolve the two stars; this star alone loses 63-82% |
| Colour in eclipse | BP-RP 1.53 (0.66 outside): only the cool giant is left |
| Spectra: gain from the 50-day swing | 192; best of 40 scrambled orders 55 |
| Planted swing of 79 km/s | recovered as 79-80 ± 2 |
| Second analysis from raw data, not told the first result | same eclipses, swing 75 ± 4 km/s, hot star heavier |
| ASAS-SN V light curve, 2015-18 (blended) | 7 points within 0.6 d of predicted mid-eclipse, all 0.33-0.38 mag faint; none elsewhere |
| Harvard plates (DASCH), 1900-89 (blended) | 7 plates of 1931-52 are 0.35-0.64 mag faint within 1 d of predicted mid-eclipse; best period 50.093 d; 600 random clocks reach at most 0.42 with 99% below 0.16 |
| Twice-per-orbit ripple | 0.4-0.6% in ZTF r and Gaia G, as for a stretched giant |

Equal masses would need two stars of about 9-10 Suns each, which their luminosities (roughly 30-150 Suns) exclude.

## Discussion
- **Solid:** the total eclipses, the period (unchanged since 1931), and that the giant's lines move on the eclipse clock.
- **Unproven:** the giant's mass. Speed, bias-corrected Gaia parallax (0.256 mas) and the ripple together favour about 0.6 Suns for the giant and 3.5 for the hot star, but the second analysis found 1-2 Suns possible, and without Gaia's tentative parallax correction the numbers rise. The hot star's own speed is not detectable in these spectra.
- **Open:** the giant's speeds lead the eclipse clock by about 0.02 cycles, probably because the hot star's hydrogen lines blend with the calcium lines; a third star is not excluded. The hot star is 9,500-16,000 K.
- **Already known:** the eclipses and period, as ASASSN-V J072207.51-060402.8 (VSX). **Not checked:** SIMBAD (mirrors unreachable). The star's ID is in the preselection list of Frostbyrne/gaia-dr4-fading-stars, with no period or claim.
- **Decisive check:** a few sharp spectra near 12 January and 6 February 2027 (fastest motion), and one during the total eclipse of 24-25 January.
