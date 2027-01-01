---
id: four-unlisted-gravity-lenses-ztf
name: "AT 2025mmn and three more lens candidates from ZTF"
batch_count: 4
short_description: "Four stars that flared once, as if unseen objects passed in front and magnified them; one was already reported"
claim: "Candidate gravitational microlensing events, four of them, all in the Transient Name Server as type unknown. The KATS survey had already reported AT 2025vjk as a lens candidate (KATS25Q005, 22 August 2025); the other three are on none of the lens lists we checked. AT 2025mmn = ZTF25aanzxdg = Gaia DR4 4149050321968631424 (7 times brighter on 4 September 2025, crossing time 99 days), AT 2025vjk = ZTF25abcwzci = Gaia DR4 4078221191620409216 (12 times, 28 August 2025, 21 days), AT 2021abhy = ZTF21achpmif = Gaia DR4 4202626774775488000 (roughly 50 to 100 times, 15 October 2021, about 55 to 95 days) and AT 2021lhv = ZTF21aazezpu = Gaia DR4 4115924991509047936 (roughly 50 to 85 times, 5 May 2021, about 25 to 40 days). A single lens beats a free lopsided bump by 52 to 244 in misfit with one parameter fewer. SPHEREx saw both 2025 stars change by the same factor in all infrared bands. Not confirmed; no spectra."
claim_type: "candidate, archival photometry search"
status: candidate
kind: microlensing-candidate
uat:
  - "Gravitational microlensing"
  - "Late-type giant stars"
  - "Time domain astronomy"
  - "Sky surveys"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: "findings/assets/four-unlisted-gravity-lenses-ztf/cutout.webp"
  cutout_label: "AT 2025mmn at rest, Pan-STARRS colour (N up, E left)"
  fov_arcsec: 75
  survey: auto
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 265.809093
  dec_deg: -14.942148
  epoch_mjd: null
identifiers:
  - "Gaia DR4 4149050321968631424"
  - "AT 2025mmn"
  - "ZTF25aanzxdg"
  - "TIC 418332674"
  - "Gaia DR4 4078221191620409216"
  - "AT 2025vjk"
  - "ZTF25abcwzci"
  - "TIC 177865901"
  - "Gaia DR4 4202626774775488000"
  - "AT 2021abhy"
  - "ZTF21achpmif"
  - "ATLAS21bjyx"
  - "Gaia DR4 4115924991509047936"
  - "AT 2021lhv"
  - "ZTF21aazezpu"
summary_rows:
  - label: "AT 2025mmn, Serpens"
    value: "7 times brighter, crossing 99 days"
    dim: "peak 4 September 2025; giant star, G 17.1"
  - label: "AT 2025vjk, Sagittarius"
    value: "12 times, 21 days"
    dim: "peak 28 August 2025; giant star, G 16.6"
  - label: "AT 2021abhy, Aquila"
    value: "about 50 to 100 times"
    dim: "peak 15 October 2021; r 21.0 at rest, 16.7 at best"
  - label: "AT 2021lhv, Ophiuchus"
    value: "about 50 to 85 times"
    dim: "peak 5 May 2021; r 20.7 at rest, 16.6 at best"
  - label: "lens against plain bump"
    value: "better by 244, 52, 90 and 75"
    dim: "misfit (robust chi-square), same order as above"
  - label: "searched"
    value: "103 million red-light curves"
    dim: "ZTF DR24, 354 patches more than 7.27 degrees from the plane"
viewer_data:
  plot:
    mode: timeseries
    x_label: "MJD"
    y_label: "AT 2025mmn, times brighter than at rest"
    invert_y: false
    series:
      - label: "ZTF red"
        color: "#c2571a"
        style: points
        points: [[58217.5, 0.99, 0.02], [58246.4, 0.98, 0.02], [58249.4, 1.15, 0.02], [58256.4, 0.98, 0.02], [58273.4, 1.0, 0.02], [58276.4, 1.0, 0.02], [58279.4, 0.97, 0.02], [58283.3, 0.99, 0.02], [58292.3, 1.0, 0.02], [58304.3, 1.0, 0.02], [58305.3, 1.0, 0.02], [58306.3, 0.99, 0.02], [58338.2, 1.01, 0.02], [58348.2, 0.98, 0.02], [58582.4, 1.0, 0.02], [58585.4, 0.99, 0.02], [58593.4, 0.96, 0.02], [58598.4, 0.98, 0.02], [58607.4, 1.01, 0.02], [58634.4, 1.0, 0.02], [58637.3, 0.99, 0.02], [58640.3, 1.0, 0.02], [58643.3, 1.0, 0.02], [58646.3, 1.0, 0.02], [58649.3, 0.97, 0.02], [58653.4, 0.97, 0.02], [58658.3, 1.0, 0.02], [58660.3, 1.0, 0.02], [58661.3, 1.0, 0.02], [58662.3, 1.02, 0.02], [58663.3, 1.0, 0.02], [58665.3, 1.03, 0.02], [58666.3, 1.0, 0.02], [58667.3, 1.0, 0.02], [58668.3, 1.02, 0.02], [58669.2, 1.0, 0.02], [58670.2, 1.01, 0.02], [58671.2, 1.01, 0.02], [58672.3, 1.01, 0.02], [58673.3, 1.0, 0.02], [58674.3, 1.02, 0.02], [58680.3, 1.01, 0.02], [58685.2, 1.03, 0.02], [58692.3, 0.99, 0.02], [58694.3, 1.01, 0.02], [58707.2, 0.98, 0.02], [58712.2, 1.01, 0.02], [58715.1, 1.01, 0.02], [58720.1, 1.01, 0.02], [58723.2, 1.0, 0.02], [58724.2, 1.03, 0.02], [58726.1, 0.97, 0.02], [58879.6, 1.23, 0.03], [58964.4, 0.99, 0.02], [58967.4, 1.01, 0.02], [58973.4, 0.98, 0.02], [58976.3, 0.99, 0.02], [58987.4, 1.03, 0.02], [58997.3, 1.03, 0.02], [59011.3, 1.01, 0.02], [59014.3, 0.98, 0.02], [59020.3, 1.0, 0.02], [59064.3, 0.98, 0.02], [59248.6, 0.99, 0.02], [59273.5, 0.96, 0.02], [59275.5, 1.02, 0.02], [59297.4, 1.01, 0.02], [59301.4, 0.97, 0.02], [59303.5, 0.98, 0.02], [59308.5, 0.99, 0.02], [59310.5, 1.0, 0.02], [59314.5, 1.02, 0.02], [59316.5, 0.99, 0.02], [59319.4, 1.19, 0.02], [59335.5, 0.95, 0.02], [59339.5, 1.0, 0.02], [59341.4, 0.99, 0.02], [59358.3, 1.01, 0.02], [59366.4, 1.03, 0.02], [59368.4, 0.99, 0.02], [59376.3, 1.02, 0.02], [59378.3, 1.02, 0.02], [59380.3, 1.02, 0.02], [59382.3, 1.01, 0.02], [59384.3, 1.0, 0.02], [59386.4, 0.98, 0.02], [59390.3, 0.97, 0.02], [59394.3, 1.03, 0.02], [59396.3, 1.02, 0.02], [59401.3, 1.01, 0.02], [59408.3, 1.01, 0.02], [59410.2, 1.0, 0.02], [59418.3, 0.98, 0.02], [59427.2, 0.96, 0.02], [59429.2, 1.03, 0.02], [59447.2, 1.0, 0.02], [59450.2, 1.03, 0.02], [59458.2, 1.02, 0.02], [59460.2, 0.97, 0.02], [59465.2, 1.05, 0.02], [59467.1, 1.0, 0.02], [59469.2, 1.02, 0.02], [59473.1, 0.95, 0.02], [59476.2, 1.0, 0.02], [59478.2, 0.98, 0.02], [59638.5, 0.95, 0.02], [59673.5, 0.95, 0.02], [59677.4, 0.97, 0.02], [59679.4, 1.02, 0.02], [59683.4, 0.97, 0.02], [59684.4, 0.98, 0.02], [59687.4, 0.99, 0.02], [59693.4, 1.0, 0.02], [59700.4, 0.98, 0.02], [59702.4, 1.02, 0.02], [59708.4, 1.01, 0.02], [59710.4, 0.99, 0.02], [59712.4, 0.99, 0.02], [59714.4, 0.98, 0.02], [59718.3, 1.0, 0.02], [59721.4, 1.03, 0.02], [59726.4, 1.02, 0.02], [59729.4, 1.02, 0.02], [59734.3, 1.04, 0.02], [59736.4, 1.0, 0.02], [59738.3, 1.02, 0.02], [59740.3, 1.03, 0.02], [59742.4, 0.98, 0.02], [59747.4, 1.01, 0.02], [59751.4, 1.0, 0.02], [59756.3, 1.03, 0.02], [59758.3, 1.0, 0.02], [59760.3, 1.04, 0.02], [59762.3, 1.02, 0.02], [59764.3, 1.01, 0.02], [59773.3, 0.98, 0.02], [59775.3, 1.0, 0.02], [59782.3, 0.99, 0.02], [59786.3, 1.03, 0.02], [59788.3, 0.98, 0.02], [59790.3, 1.0, 0.02], [59797.2, 1.04, 0.02], [59801.2, 1.0, 0.02], [59804.2, 1.01, 0.02], [59806.2, 1.03, 0.02], [59808.2, 1.0, 0.02], [59810.2, 0.99, 0.02], [59814.2, 0.98, 0.02], [59816.2, 1.02, 0.02], [59818.2, 1.03, 0.02], [59820.2, 0.99, 0.02], [59823.2, 0.99, 0.02], [59825.2, 1.02, 0.02], [60016.5, 0.97, 0.02], [60021.5, 0.92, 0.02], [60032.4, 0.96, 0.02], [60043.5, 1.03, 0.02], [60055.5, 0.99, 0.02], [60057.4, 1.01, 0.02], [60059.5, 1.01, 0.02], [60063.5, 1.01, 0.02], [60067.4, 0.94, 0.02], [60078.4, 1.02, 0.02], [60081.5, 0.99, 0.02], [60083.4, 0.99, 0.02], [60085.4, 1.0, 0.02], [60087.4, 1.02, 0.02], [60089.4, 1.0, 0.02], [60091.4, 1.0, 0.02], [60093.4, 1.04, 0.02], [60098.4, 0.92, 0.02], [60101.4, 1.02, 0.02], [60114.4, 0.99, 0.02], [60117.3, 1.01, 0.02], [60119.3, 1.0, 0.02], [60121.3, 1.01, 0.02], [60125.3, 1.03, 0.02], [60133.2, 0.98, 0.02], [60135.3, 1.02, 0.02], [60139.3, 0.97, 0.02], [60143.3, 1.0, 0.02], [60147.3, 1.0, 0.02], [60152.2, 0.99, 0.02], [60159.3, 0.99, 0.02], [60163.3, 1.01, 0.02], [60169.3, 0.99, 0.02], [60173.2, 1.03, 0.02], [60184.2, 0.98, 0.02], [60186.2, 1.0, 0.02], [60200.2, 0.99, 0.02], [60202.2, 1.0, 0.02], [60204.1, 0.99, 0.02], [60207.1, 1.0, 0.02], [60216.1, 0.98, 0.02], [60391.4, 1.01, 0.02], [60396.5, 1.01, 0.02], [60398.4, 0.97, 0.02], [60408.4, 1.01, 0.02], [60413.4, 1.0, 0.02], [60417.4, 1.0, 0.02], [60420.4, 1.01, 0.02], [60429.4, 0.99, 0.02], [60432.5, 1.05, 0.02], [60434.4, 1.01, 0.02], [60440.4, 0.99, 0.02], [60442.4, 1.02, 0.02], [60444.4, 1.05, 0.02], [60451.3, 1.01, 0.02], [60456.3, 0.97, 0.02], [60458.4, 1.03, 0.02], [60463.4, 0.97, 0.02], [60468.4, 1.02, 0.02], [60470.3, 1.0, 0.02], [60472.3, 1.02, 0.02], [60475.3, 1.04, 0.02], [60477.4, 1.03, 0.02], [60480.4, 1.02, 0.02], [60484.4, 0.94, 0.02], [60489.3, 0.99, 0.02], [60491.4, 1.01, 0.02], [60505.2, 1.04, 0.02], [60508.3, 1.02, 0.02], [60511.3, 0.94, 0.02], [60513.3, 0.92, 0.02], [60515.3, 0.99, 0.02], [60524.2, 1.04, 0.02], [60528.2, 0.99, 0.02], [60530.2, 1.03, 0.02], [60540.2, 1.01, 0.02], [60546.3, 0.94, 0.02], [60550.2, 1.0, 0.02], [60561.2, 1.03, 0.02], [60566.2, 1.04, 0.02], [60571.2, 0.99, 0.02], [60757.5, 1.1, 0.02], [60759.5, 1.16, 0.02], [60774.5, 1.15, 0.02], [60776.4, 1.12, 0.02], [60785.4, 1.14, 0.02], [60787.5, 1.17, 0.02], [60789.4, 1.19, 0.02], [60797.4, 1.19, 0.02], [60804.4, 1.19, 0.02], [60817.4, 1.33, 0.03], [60821.4, 1.31, 0.03], [60823.3, 1.4, 0.03], [60826.4, 1.32, 0.03], [60829.3, 1.38, 0.03], [60832.3, 1.33, 0.03], [60834.4, 1.41, 0.03], [60839.3, 1.47, 0.03], [60841.4, 1.5, 0.03], [60843.3, 1.5, 0.03], [60849.3, 1.61, 0.03], [60851.4, 1.63, 0.03], [60853.3, 1.66, 0.03], [60856.4, 1.67, 0.03], [60858.4, 1.75, 0.04], [60860.3, 1.78, 0.04], [60861.3, 1.75, 0.04], [60862.3, 1.83, 0.04], [60863.3, 1.86, 0.04], [60866.3, 1.85, 0.04], [60867.3, 1.85, 0.04], [60868.3, 1.95, 0.04], [60869.3, 1.93, 0.04], [60870.3, 2.0, 0.04], [60871.3, 1.99, 0.04], [60872.3, 2.08, 0.04], [60875.3, 2.2, 0.05], [60877.2, 2.24, 0.05], [60878.3, 2.3, 0.05], [60879.2, 2.35, 0.05], [60880.3, 2.37, 0.05], [60881.3, 2.49, 0.05], [60882.3, 2.5, 0.05], [60883.2, 2.51, 0.05], [60884.3, 2.56, 0.05], [60885.2, 2.64, 0.06], [60886.2, 2.69, 0.06], [60889.3, 2.9, 0.06], [60890.2, 2.84, 0.06], [60894.2, 3.11, 0.06], [60895.2, 3.29, 0.07], [60896.2, 3.38, 0.07], [60897.2, 3.42, 0.07], [60898.2, 3.6, 0.07], [60899.3, 3.62, 0.08], [60900.3, 3.77, 0.08], [60902.2, 4.08, 0.09], [60908.2, 5.04, 0.11], [60910.2, 5.42, 0.11], [60917.2, 6.55, 0.14], [60921.1, 6.75, 0.14], [60923.2, 7.01, 0.15], [60926.2, 6.64, 0.14], [60928.2, 6.63, 0.14], [60933.2, 5.68, 0.12]]
      - label: "ZTF green"
        color: "#2a7f8e"
        style: points
        points: [[58205.5, 0.94, 0.03], [58208.5, 0.88, 0.03], [58246.5, 1.02, 0.04], [58249.4, 0.97, 0.04], [58273.5, 1.02, 0.04], [58276.4, 0.99, 0.04], [58279.3, 0.98, 0.04], [58283.3, 1.02, 0.04], [58286.3, 0.99, 0.04], [58289.2, 1.04, 0.04], [58292.2, 1.01, 0.04], [58301.3, 1.04, 0.04], [58304.3, 0.98, 0.04], [58329.2, 1.02, 0.04], [58331.3, 1.05, 0.04], [58338.2, 0.97, 0.04], [58345.2, 0.97, 0.04], [58363.2, 0.98, 0.04], [58574.4, 1.02, 0.04], [58582.5, 1.01, 0.04], [58593.5, 0.96, 0.04], [58599.4, 1.04, 0.04], [58617.4, 1.04, 0.04], [58637.4, 0.95, 0.04], [58643.3, 1.03, 0.04], [58649.4, 1.03, 0.04], [58653.3, 1.03, 0.04], [58658.2, 1.0, 0.04], [58671.3, 1.01, 0.04], [58674.2, 0.97, 0.04], [58680.2, 1.03, 0.04], [58684.3, 0.91, 0.03], [58712.2, 0.97, 0.04], [58715.2, 0.98, 0.04], [58720.2, 0.99, 0.04], [58723.2, 0.94, 0.03], [58726.2, 1.0, 0.04], [58728.2, 1.01, 0.04], [58749.1, 0.92, 0.03], [58757.2, 0.96, 0.04], [58940.5, 0.99, 0.04], [58964.4, 1.04, 0.04], [58970.4, 0.98, 0.04], [58973.4, 0.99, 0.04], [58976.5, 0.94, 0.03], [58987.4, 0.99, 0.04], [58997.4, 0.96, 0.04], [59011.3, 1.06, 0.04], [59014.3, 1.02, 0.04], [59023.3, 0.98, 0.04], [59027.2, 0.98, 0.04], [59030.3, 1.0, 0.04], [59036.2, 1.06, 0.04], [59039.3, 0.9, 0.03], [59042.3, 1.01, 0.04], [59045.3, 1.01, 0.04], [59064.2, 0.84, 0.03], [59291.5, 1.0, 0.04], [59301.5, 1.1, 0.04], [59308.5, 1.05, 0.04], [59310.5, 0.97, 0.04], [59314.5, 0.98, 0.04], [59316.4, 0.94, 0.03], [59319.4, 0.96, 0.04], [59324.4, 1.0, 0.04], [59328.4, 1.08, 0.04], [59335.4, 0.88, 0.03], [59337.4, 0.96, 0.04], [59339.4, 0.96, 0.04], [59343.4, 1.01, 0.04], [59345.4, 0.99, 0.04], [59349.4, 0.99, 0.04], [59352.4, 0.99, 0.04], [59354.4, 0.89, 0.03], [59358.4, 1.17, 0.04], [59366.3, 1.0, 0.04], [59370.4, 1.01, 0.04], [59374.4, 1.04, 0.04], [59376.4, 1.0, 0.04], [59378.3, 1.03, 0.04], [59390.3, 0.96, 0.04], [59392.3, 1.03, 0.04], [59394.3, 1.01, 0.04], [59399.3, 1.02, 0.04], [59401.3, 0.95, 0.04], [59403.3, 0.97, 0.04], [59406.2, 1.05, 0.04], [59408.3, 1.07, 0.04], [59412.3, 1.04, 0.04], [59425.2, 1.01, 0.04], [59427.3, 1.03, 0.04], [59429.3, 1.01, 0.04], [59434.2, 1.01, 0.04], [59439.2, 0.96, 0.04], [59447.2, 1.0, 0.04], [59450.2, 1.01, 0.04], [59454.2, 0.97, 0.04], [59460.2, 1.0, 0.04], [59463.2, 0.99, 0.04], [59469.2, 1.03, 0.04], [59473.2, 0.99, 0.04], [59476.1, 1.03, 0.04], [59486.1, 0.97, 0.04], [59641.5, 1.05, 0.04], [59684.5, 0.98, 0.04], [59687.4, 0.99, 0.04], [59693.5, 0.99, 0.04], [59697.4, 0.99, 0.04], [59700.5, 0.97, 0.04], [59712.4, 1.02, 0.04], [59714.3, 1.08, 0.04], [59724.4, 1.03, 0.04], [59729.4, 0.97, 0.04], [59732.4, 0.99, 0.04], [59734.3, 1.05, 0.04], [59738.4, 1.06, 0.04], [59740.4, 0.97, 0.04], [59742.4, 1.02, 0.04], [59747.3, 0.99, 0.04], [59749.4, 1.05, 0.04], [59756.3, 0.98, 0.04], [59766.3, 1.01, 0.04], [59769.3, 0.96, 0.04], [59788.3, 1.05, 0.04], [59790.2, 1.04, 0.04], [59793.3, 0.98, 0.04], [59806.2, 0.95, 0.04], [59808.2, 0.99, 0.04], [59810.2, 1.01, 0.04], [59812.2, 1.0, 0.04], [59816.2, 1.07, 0.04], [59823.2, 1.03, 0.04], [59825.2, 1.06, 0.04], [59828.2, 0.94, 0.03], [59830.2, 1.11, 0.04], [59840.2, 1.03, 0.04], [59842.1, 0.94, 0.03], [59844.2, 1.02, 0.04], [60016.5, 0.96, 0.04], [60043.4, 1.03, 0.04], [60050.5, 1.05, 0.04], [60053.5, 1.01, 0.04], [60055.5, 0.98, 0.04], [60059.5, 1.08, 0.04], [60061.4, 1.04, 0.04], [60075.5, 1.01, 0.04], [60078.4, 0.99, 0.04], [60081.4, 1.0, 0.04], [60085.4, 0.98, 0.04], [60087.4, 1.05, 0.04], [60089.4, 0.99, 0.04], [60091.4, 0.95, 0.03], [60094.4, 1.03, 0.04], [60098.3, 0.98, 0.04], [60101.4, 0.92, 0.03], [60114.4, 1.0, 0.04], [60117.4, 0.97, 0.04], [60119.3, 1.07, 0.04], [60121.4, 1.03, 0.04], [60123.3, 1.0, 0.04], [60125.4, 1.03, 0.04], [60133.3, 1.08, 0.04], [60137.3, 1.04, 0.04], [60143.3, 0.99, 0.04], [60145.4, 1.01, 0.04], [60147.3, 0.98, 0.04], [60150.2, 1.0, 0.04], [60152.2, 1.0, 0.04], [60161.3, 1.0, 0.04], [60163.3, 0.98, 0.04], [60171.3, 1.05, 0.04], [60173.2, 1.06, 0.04], [60184.2, 1.01, 0.04], [60186.2, 1.01, 0.04], [60188.2, 1.01, 0.04], [60194.2, 1.0, 0.04], [60202.2, 0.96, 0.04], [60369.5, 0.99, 0.04], [60388.4, 1.09, 0.04], [60391.5, 1.0, 0.04], [60398.5, 1.06, 0.04], [60404.4, 0.97, 0.04], [60417.4, 1.03, 0.04], [60422.4, 1.04, 0.04], [60429.5, 1.07, 0.04], [60434.4, 1.03, 0.04], [60440.4, 1.04, 0.04], [60442.4, 1.01, 0.04], [60446.4, 1.0, 0.04], [60448.4, 1.04, 0.04], [60451.4, 1.05, 0.04], [60456.4, 1.02, 0.04], [60460.4, 1.02, 0.04], [60463.3, 0.96, 0.04], [60468.4, 1.05, 0.04], [60470.4, 1.02, 0.04], [60472.4, 1.03, 0.04], [60475.4, 1.0, 0.04], [60477.3, 1.07, 0.04], [60484.3, 0.99, 0.04], [60489.4, 1.01, 0.04], [60491.3, 0.93, 0.03], [60498.2, 0.98, 0.04], [60500.3, 1.02, 0.04], [60503.2, 1.03, 0.04], [60508.2, 1.01, 0.04], [60511.2, 0.98, 0.04], [60513.2, 0.89, 0.03], [60517.2, 1.04, 0.04], [60521.2, 0.98, 0.04], [60526.3, 0.99, 0.04], [60530.3, 1.07, 0.04], [60540.2, 1.06, 0.04], [60544.2, 1.06, 0.04], [60546.2, 1.02, 0.04], [60548.2, 1.06, 0.04], [60550.2, 1.03, 0.04], [60553.2, 0.94, 0.03], [60555.2, 0.99, 0.04], [60557.2, 1.04, 0.04], [60571.1, 1.07, 0.04], [60750.5, 1.08, 0.04], [60757.5, 1.11, 0.04], [60759.5, 1.1, 0.04], [60764.5, 1.15, 0.04], [60772.5, 1.13, 0.04], [60774.5, 1.09, 0.04], [60776.5, 1.22, 0.04], [60787.4, 1.12, 0.04], [60789.4, 1.15, 0.04], [60795.3, 1.16, 0.04], [60817.4, 1.31, 0.05], [60821.3, 1.32, 0.05], [60823.3, 1.33, 0.05], [60829.4, 1.41, 0.05], [60832.4, 1.48, 0.05], [60843.3, 1.59, 0.06], [60849.2, 1.61, 0.06], [60853.4, 1.73, 0.06], [60856.3, 1.69, 0.06], [60858.4, 1.74, 0.06], [60860.2, 1.79, 0.07], [60862.3, 1.85, 0.07], [60866.2, 1.94, 0.07], [60867.2, 1.95, 0.07], [60868.2, 1.94, 0.07], [60869.2, 2.01, 0.07], [60870.2, 2.05, 0.08], [60875.2, 2.19, 0.08], [60876.2, 2.26, 0.08], [60877.3, 2.33, 0.09], [60878.2, 2.34, 0.09], [60881.2, 2.46, 0.09], [60882.3, 2.57, 0.09], [60884.2, 2.64, 0.1], [60885.2, 2.65, 0.1], [60887.2, 2.79, 0.1], [60896.2, 3.52, 0.13], [60897.2, 3.48, 0.13], [60898.2, 3.64, 0.13], [60899.2, 3.76, 0.14], [60904.2, 4.39, 0.16], [60908.2, 4.98, 0.18], [60917.2, 6.7, 0.25], [60921.2, 7.01, 0.26], [60923.1, 7.23, 0.27], [60928.2, 7.05, 0.26], [60930.1, 6.7, 0.25], [60933.1, 5.87, 0.22], [60935.1, 5.46, 0.2], [60939.1, 4.74, 0.18]]
      - label: "ZTF red, 2026 alerts"
        color: "#e0a070"
        style: points
        points: [[61120.5, 1.05, 0.02], [61127.5, 1.05, 0.02], [61129.4, 1.06, 0.02], [61148.4, 1.04, 0.02], [61155.4, 1.05, 0.02], [61158.4, 1.02, 0.02], [61160.4, 1.05, 0.02], [61161.5, 1.03, 0.02], [61162.4, 1.1, 0.02], [61168.5, 1.2, 0.03], [61169.4, 1.03, 0.02], [61170.5, 1.05, 0.02], [61175.4, 1.02, 0.02], [61180.4, 1.05, 0.02], [61181.4, 1.03, 0.02], [61183.4, 0.99, 0.02], [61184.4, 1.0, 0.02], [61194.3, 1.02, 0.02], [61195.4, 1.02, 0.02], [61196.5, 1.12, 0.02], [61197.3, 1.0, 0.02], [61205.3, 1.0, 0.02], [61222.3, 1.06, 0.02], [61225.4, 1.04, 0.02], [61229.3, 1.0, 0.02], [61233.3, 1.0, 0.02], [61237.3, 0.97, 0.02], [61238.3, 1.01, 0.02], [61241.2, 0.97, 0.02], [61242.4, 1.02, 0.02], [61243.2, 1.0, 0.02], [61244.3, 0.98, 0.02], [61254.2, 1.0, 0.02], [61256.3, 0.97, 0.02]]
reproduce:
  command: "cd findings/code/four-unlisted-gravity-lenses-ztf && python3 fit_flares.py"
  files:
    - path: findings/code/four-unlisted-gravity-lenses-ztf/fit_flares.py
      label: "Refits all eleven flares as a lens and as a plain bump (seconds; numpy, scipy, pandas)"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/ztf_nightly.csv
      label: "Nightly ZTF brightness of the eleven stars"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/eleven_flares.csv
      label: "Positions, names and fits: four strong, seven weaker"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/all_279_flares.csv
      label: "All single flares that passed the search, with both misfits"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/planted_flares.csv
      label: "How many made-up lens flares the search found"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/spherex_serpens.csv
      label: "SPHEREx brightness of AT 2025mmn by season and colour"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/spherex_sagittarius.csv
      label: "SPHEREx brightness of AT 2025vjk, each picture"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/lens_weight_serpens.csv
      label: "Weight and kind of the lens of AT 2025mmn, twelve versions"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/scanlib.py
      label: "The search itself, for reading"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/vet.py
      label: "Joint fits of all colours, for reading"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/triage.py
      label: "Cuts, for reading"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/fair.py
      label: "Lens against plain bump, for reading"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/plant.py
      label: "Planted flares, for reading"
    - path: findings/code/four-unlisted-gravity-lenses-ztf/flip.py
      label: "Upside-down control, for reading"
  repo: null
  data_inputs: "ZTF DR24 light curves (IRSA public bucket); ZTF alerts through ALeRCE; SPHEREx spectral images (IRSA); 2MASS; Gaia DR4"
links:
  - label: "KATS25Q005 = AT 2025vjk, the KATS report"
    url: "https://xjltp.china-vo.org/kats25q005.html"
  - label: "Star Hunter report 237, with pictures and tables"
    url: "https://starhunter.fun/result/237"
  - label: "Lensing events in five years of ZTF (Zhai et al. 2025)"
    url: "https://arxiv.org/abs/2311.18627"
credit:
  observed_by: "ZTF; ATLAS; SPHEREx (NASA/JPL-Caltech); Gaia (ESA, DPAC); 2MASS; Pan-STARRS"
  measured_by: "ZTF DR24 and ZTF alerts; Derek Gathright with Claude (search, fits and SPHEREx brightness)"
  found_by: "The flares were first reported by ZTF and ATLAS. Fink and ALeRCE software tagged AT 2025mmn as a possible lens, and Fink also AT 2025vjk. The KATS team (Xingming Observatory) found AT 2025vjk and reported it as a lens candidate, KATS25Q005, on 22 August 2025. Derek Gathright (@derek), with Claude (Anthropic), fitted and tested them in a Star Hunter darklens hunt"
data:
  survey: "ZTF, SPHEREx, Gaia, 2MASS"
  release: "ZTF DR24 and alerts to 2026; SPHEREx quick release; Gaia DR4"
  usage_rules: "Public archives; acknowledgements below. No OGLE, KMTNet or MOA brightness data were used."
known_check:
  date: "2026-12-31"
  sources:
    - "Transient Name Server (daily copies) and Rochester list: all four listed, type unknown, no lens named"
    - "Brokers: Fink tags AT 2025mmn and AT 2025vjk as microlensing candidates by machine; ALeRCE tags the first the same way and calls the second a nova or cataclysmic star; ALeRCE has no class for the 2021 pair"
    - "Lens lists: Gaia DR4 lensing table, Gaia alerts, OGLE and KMTNet event lists that were open, Zhai et al. 2025, Medford et al. 2023, Rodriguez et al. 2022: none has them"
    - "SIMBAD and VSX (mirrors): not listed"
    - "Skydex: every finding searched by Gaia number, name and position. The 344-million-star ZTF plane sweep covers the band inside 7.27 degrees, which this search left out"
    - "KATS survey site (added 2027-01-01): AT 2025vjk is listed there as a lens candidate, KATS25Q005; the other three are not"
    - "Zenodo and web searches: nothing found"
  result: "AT 2025vjk was already reported as a lens candidate by KATS. For the other three, no report naming or testing them as lenses was found, beyond the automatic broker tags."
reported_to: "Star Hunter report 237 (https://starhunter.fun/result/237); no astronomical authority yet"
---

## Plain-language summary
When an unseen object passes almost exactly in front of a distant star, its gravity works like a magnifying glass. The star brightens smoothly, once, by the same factor in every colour, then goes back to normal. We found four flares that look like this. Each was already logged by sky surveys. One, AT 2025vjk, had been reported as a likely lens by the KATS survey; the others were logged only as unknown lights. Two rose so far that a star too faint for most telescopes became about 50 times brighter for a few days.

## Introduction
Lens hunters mostly watch the crowded centre of the Milky Way. Lenses farther out are rarer and easier to miss. We searched ZTF's newest public release there.

## Methods
We scanned 103 million red-light curves for one smooth rise in an otherwise flat star, then fitted every colour together. Each flare was fitted twice: as a single lens, and as a bump free to choose its height, rise time, fall time and pointedness. For the 2025 pair we measured SPHEREx infrared pictures, which the search never used.

## Results
| Star | Peak | Times brighter | Crossing time (days) | Lens better by |
| --- | --- | --- | --- | --- |
| AT 2025mmn | 4 Sep 2025 | 7.2 | 98.9 +/- 0.8 | 244 |
| AT 2025vjk | 28 Aug 2025 | 12.1 | 20.8 +/- 0.4 | 52 |
| AT 2021abhy | 15 Oct 2021 | about 50 to 100 | 78 +/- 12 | 90 |
| AT 2021lhv | 5 May 2021 | about 50 to 85 | 33 +/- 8 | 75 |

**Tests that held up**
- **Infrared.** From 0.75 to 4.4 micron, AT 2025mmn was about 6 to 9 times brighter near its peak and back to normal in 2026. Its extra light divided by its light at rest is 0.96 +/- 0.21 (J), 0.96 +/- 0.19 (H) and 0.85 +/- 0.19 (K); a lens needs one value for all. AT 2025vjk also passed, while it was fading.
- **Second telescope.** ATLAS reported AT 2021abhy at magnitude 18.3 six days before its peak. Our curve, fitted without that point, expects about 18.7 in red light. The ATLAS filter is not stated.
- **Colour.** Near their peaks, the extra light of the 2021 pair had g minus r of 1.0 to 1.3, much redder than typical outbursts of cataclysmic stars. The stars at rest have 0.8 and 0.9 in Pan-STARRS.
- **Control.** In 16 patches with every curve turned upside down, no flare favoured a lens.
- **Known lenses.** The search found 13 listed events without being told. Of planted flares with enough visits, it found about 40 percent.

## Discussion
What the lenses are is open. For AT 2025mmn a simple Milky Way model gives about 0.7 Suns, with a wide range. A living star (35 to 53 percent) is about as likely as a dead one: white dwarf, neutron star or black hole. The Earth's motion left no clear mark on the curve, so this rests mostly on the model.

Limits: few nights cover the falling side of AT 2025mmn. The 2021 pair have few points at the top, and light from neighbours could make the true magnification larger. AT 2021lhv has a star 2.1 arcsec away and was seen by ZTF only. No spectra exist that we know of.

Seven weaker flares are in the table of eleven. A plain bump fits them as well as a lens, which is also true of most listed ZTF lenses here, so they are leads only.

## Acknowledgements
Based on observations obtained with the Samuel Oschin 48-inch Telescope as part of the Zwicky Transient Facility project, supported by the National Science Foundation and an international collaboration. This publication makes use of data products from SPHEREx, a joint project of JPL and Caltech funded by NASA, from 2MASS, and from ESA's Gaia mission, processed by DPAC. We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts). We used the ALeRCE and Fink brokers and Pan-STARRS1 images from MAST. OGLE event list: Udalski et al. 2015, Acta Astron. 65, 1. KMTNet event list: Kim et al. 2016, JKAS 49, 37.
