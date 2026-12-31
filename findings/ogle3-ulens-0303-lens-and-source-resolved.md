---
id: ogle3-ulens-0303-lens-and-source-resolved
name: "OGLE3-ULENS-0303"
short_description: "Two stars that seemed to line up in 2007 and made one flare may now be seen side by side"
claim: "Candidate: the lens of the 2007 microlensing event OGLE-III BLG103.3.25608 is the red dwarf Gaia DR4 4056229516111352064 (about 450 pc, 25.9 mas/yr), and Euclid pictures of 24 March 2025 show a star 3.6 mag fainter, 363 mas away and 48 mas from the place forecast for the magnified star. About 1 in 100 ordinary stars match as well by luck. The lens weighs about 0.37 Suns by its light but 0.77 to 0.96 by gravity, so the case is open."
claim_type: "candidate, archival imaging and astrometry"
status: candidate
kind: microlensing-lens
uat:
  - "Gravitational microlensing"
  - "M dwarf stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: "findings/assets/ogle3-ulens-0303-lens-and-source-resolved/cutout.webp"
  cutout_label: "Euclid VIS, 2025-03-24, median of 12 (N up, E left)"
  fov_arcsec: 2.6
  survey: auto
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 269.228522
  dec_deg: -30.096169
  epoch_mjd: null
identifiers:
  - "OGLE3-ULENS-0303"
  - "OGLE-III BLG103.3.25608"
  - "Gaia DR4 4056229516111352064"
  - "Gaia DR3 4056229511730694528"
summary_rows:
  - label: "near star (the lens)"
    value: "G 18.27, about 450 pc"
    dim: "Gaia DR4 parallax 2.17 +/- 0.27 mas"
  - label: "faint star, March 2025"
    value: "245 mas E, 268 mas N"
    dim: "8 mas scatter between 12 exposures; 3.6 mag fainter"
  - label: "forecast, made first"
    value: "277 mas E, 232 mas N"
    dim: "+/- 50 mas on each axis"
  - label: "lucky match"
    value: "5 of 509 ordinary stars"
    dim: "0.5 percent with the forecast turned to eight directions"
  - label: "weight from light"
    value: "0.37 Suns (0.33 to 0.44)"
    dim: "infrared brightness and distance"
  - label: "weight from gravity"
    value: "0.77 to 0.96 Suns"
    dim: "0.26 (0.15 to 0.43) from the published flare length alone"
viewer_data:
  plot:
    made_from: {"file": "findings/code/ogle3-ulens-0303-lens-and-source-resolved/sky_offsets.csv", "x": "east_mas", "y": ["north_mas"], "by": "what"}
    mode: "scatter"
    x_label: "East of the near star (thousandths of an arcsecond)"
    y_label: "North of the near star (thousandths of an arcsecond)"
    invert_x: true
    series:
      - label: "Luck test: neighbours of 509 ordinary stars"
        style: points
        points:
          [[-345.8, -450.5], [445.8, -136.6], [393.2, -395.4], [457.6, 373.2], [-161.1, -397.3], [-563.5, -227.3], [-149.3, -268.6], [-249.7, -534.3],
           [174.7, 259.9], [531.8, -314.1], [-364.7, 360.8], [-185.4, 74.9], [118.9, 553.5], [490.7, -330.4], [214.4, -227.3], [-625.7, -345.3],
           [42.5, 189], [185.3, -400.6], [-262, 34.2], [-91.9, 412.3], [340.3, -371.2], [-319.5, 492.6], [-298.4, 82.3], [-243.9, 149.5],
           [63.3, -431.9], [336, 420.1], [10.7, -195], [-474.8, -120.8], [317.7, 128.8], [-265.9, 57.5], [-581.9, -111.6], [594, 180.4],
           [-397.6, -153.5], [-166.5, 19.2], [140, -76.2], [-556, -152.1], [-166.5, 659.1], [333.2, 441.6], [-236.2, 19.9], [76.1, 76.7],
           [132.2, -97.2], [-192.4, -7.5], [125.1, 155.1], [-253.4, 554.7], [192.6, -562.9], [-538.6, 262.4], [-345.8, -74.2], [-322.4, -471.4],
           [-219, -17.1], [105.5, 52.4], [187.6, -101.5], [491.8, -425.2], [318.6, 165.7], [-454.1, -14.8], [-32.1, -598.8], [-412.4, 329.4],
           [105, 619.8], [-41.9, 479.6], [79.7, 234], [-197.7, 374.9], [-95.3, -637.3], [-169.6, 151.7], [325.4, -252], [-266.1, 469.4],
           [-566.3, -65.3], [25.4, 686], [243.8, -482.2], [630.7, 238], [-255.3, 28.7], [235.8, -237.6], [361.6, -14.3], [-384.1, -262.5],
           [458.2, 13.2], [338.7, 189.2], [118.9, 165.1], [-275.3, -648.8], [-527.9, 292.6], [-579.8, 64.4], [-243.4, -20.5], [-203.5, -398.8],
           [-246.4, 217.4], [135.9, -3.5], [144.8, -77.1], [372.6, -91.1], [-92.3, 367.2], [360.3, 456.8], [617.7, 56.4], [-208.2, -540.2],
           [-482.9, 219.2], [-287.9, -210.7], [-285.8, -260.5], [-200.7, -665], [-642.4, -8.1], [-390.3, -483.6], [75.9, 176.2], [41.8, -511.5],
           [-389, -347.4], [-47.4, 631.5], [67.5, -92.5], [-107.2, -385.9], [218.1, -177.4], [-120.4, 571.2], [158.7, 26.7], [-164.2, 147.7],
           [-337.2, 450.9], [-45.9, 583.5], [256, 516.4], [-81.6, -550.6], [-638.5, -64.8], [51, 262.8], [200, 298.1], [456.3, -281.1],
           [-388.2, -360], [-438.8, 339.6], [22.1, 621.6], [-429.6, 453.9], [16.4, 541.5], [214.1, -159.7], [344.5, -410.2], [-378.5, -350.9],
           [249.9, -266.9], [-22.8, -509.4], [49.7, 200.5], [191.4, 387.4], [55.6, -657.1], [-299.1, -474.3], [137.4, -205.3], [40.3, 146.1],
           [169.5, -492.6], [-228.1, 23.7], [84.9, -100.3], [175.4, -98], [145.8, 166.7], [96.8, 131], [-312.8, -103.3], [-106.1, 424.8],
           [-241.8, 45.7], [164.3, -74], [-462.8, 252], [-158.7, -389.4], [-370.9, 172.5], [-214.7, -60.2], [100.7, 171.2], [-176.5, -116.9],
           [-596, -51.7], [-215.5, 305.5], [-416.7, 32.9], [103.7, 37.2], [102.2, 227.4], [-99.8, -591.8], [307.3, 204.7], [444.2, -407.9],
           [516, 98.7], [-213.5, 200.5], [-299.1, 514.1], [-291.6, -481], [115.1, 202.9], [-245.3, -438.6], [-81.1, 144.9], [-6.4, 259],
           [560, -206.3], [146.5, -227.5], [197.6, 642.5], [279.9, -464.5], [-280.3, -554.8], [11.2, -633.5], [576.3, -22.9], [453.6, -283.2],
           [167.6, 395.9], [230.5, 490.8], [254.3, 193.3], [-270.2, -162.9], [154.5, -213.8], [-566.3, 262.4], [392.2, -10.9], [-502.2, 357.8],
           [189.5, 424], [75.9, -257.6], [451.8, -243.1], [-439.5, -272], [-213.9, 521.8], [-29.4, 492.1], [275.4, 217.3], [-183.6, 379.5],
           [-192.9, -272.5], [-462.9, 420.6], [-558.9, 214.6], [-495, 257], [148.5, 66.7], [514.6, 396.7], [-483.7, -414.5], [-361, 196.2],
           [141.3, -165.6], [36, 191.6], [-125, -273.1], [85.4, -583.1], [-286.7, 238.9], [359.8, 471.9], [-256, -438.9], [-19.2, 131.7],
           [127.4, 149.4], [155.2, -200.4], [515.6, -242.7], [-348.8, -444], [-571.3, 218.9], [-131.2, -49.3], [117.2, -174.2], [-306.5, 95.4],
           [-216.9, -98.4], [135.3, -161.7], [-159.4, -197], [144, 204.1], [236.1, 579.7], [-35.9, 615.1], [-228.7, 652.5], [-139.2, -599.6],
           [-95.5, 267.9], [-73.1, -632.6], [-432.7, -127.1], [364.8, 233], [-66.6, -190.8], [61.6, 399], [-568.1, 92.1], [-332.9, -468.6],
           [11.5, 205.9], [-169.9, 4.4], [155.2, -87.2], [189.5, -129.7], [206.9, 84.5], [168.1, -156.4], [-525.8, 151.2], [521.7, 167.5],
           [40.2, 225], [259.4, -572.9], [-258.9, -535.4], [341.6, 206.6], [-227.8, 123.2], [338.9, -531.5], [52.5, 611.3], [323, -321.7],
           [-399.6, -491.1], [-535.6, -4], [128.2, 3.4], [-557.4, -164.9], [412.4, 134.3], [29, 111], [-71.2, -573.9], [208.3, -13.7],
           [-700.1, -68.3], [-212.2, -556.6], [-579.4, -103.7], [-291.2, -166.5], [38.2, -451.9], [506, -291.6], [446.5, -284.9], [164.4, 394.7],
           [17.2, -584.4], [-270, 491.1], [-376.2, 20.3], [-19.5, 115.3], [-563.5, -189.5], [15.6, -595.5], [-170.3, -611], [-167.3, 599.9],
           [223, -187.8], [-119.1, -326], [307.6, 331.5], [-175.2, -36.4], [-461.2, -36.8], [-150.9, 97.4], [223.2, -653.4], [435.4, 35],
           [399.5, -157.1], [-138.1, -13.3], [130.7, -159.4], [-246.9, -10], [-311.8, 173.9], [-114.2, -220.6], [-137.4, -33.7], [529.7, -266.9],
           [188.4, -98.8], [42.1, 208.7], [575.4, -112.7], [112.8, 130.6], [467.2, -196.9], [-161.7, -22.8], [61.6, 646.2], [294.8, -560.1],
           [131, -59.4], [-84.2, -222.4], [-49.9, -484.7], [496, -423.2], [-512.5, 490.1], [-526.2, 265.2], [-349.8, 59.8], [-250.8, 123],
           [216.6, -551.1], [-163.8, 492.4], [74.4, -119.7], [-273.7, -487.1], [-236.4, 35.5], [-182.8, -291], [248.5, 272.8], [134.7, -97.8],
           [104.1, 65.9], [-10.6, 292], [-13.8, 100.6], [-196.4, -82.5], [-110.2, -517.3], [-307.6, -96.3], [-104, 425.7], [198.2, -215],
           [-334.1, -490.9], [-377.8, 214], [-233.5, 115.1], [-350.4, -356], [227.9, -513.3], [123.4, -120], [236.8, -664], [-603.4, -128.9],
           [-321.2, 437], [313.2, -246.2], [-169.9, -116.5], [-335.5, -303.2], [439.6, 114], [-18.3, 104.8], [-267.9, 585.6], [-248.2, -188.8],
           [-317.9, -16.1], [-12.1, 524], [645.3, 48.6], [-209.8, 209.9], [-296.2, 522.5], [-193.2, -108.1], [544.3, 158.9], [135.7, -149.8],
           [31.8, 137], [-310.5, 356.8], [569.5, 224.7], [-132.4, -662.7], [-177.6, -59.5], [-0.2, 146.7], [100.3, 216.7], [-205.5, -518.3],
           [88.3, -110.9], [-152.8, -268.3], [-251.8, -533.4], [-123.9, 124], [-466.5, -230.5], [-482.8, -445.2], [402.3, -233.6], [406.5, 315.9],
           [227.2, 34.7], [-27.4, -590.4], [60.6, 418], [93.6, -467.2], [110.7, -144], [110.9, -177.6], [-214, -48.2], [-512.1, -186.5],
           [45, -104.4], [-225, -105.7], [-211.2, -46.8], [138.8, -138.6], [515.9, -111.5], [477.4, -295], [-213.5, -100.2], [153.9, -139.5],
           [20.9, 159.7], [424.1, 386.4], [-161.8, -599.7], [317.6, -592.7], [-255.7, -286.9], [-102.7, 474], [-197.8, -54.5], [74.4, -121.4],
           [92.9, 54.8], [44.8, 413.4], [-148.6, 323.4], [-186.7, -271.9], [-451.6, 435], [-536.7, 196.1], [-176.6, 564.4], [198.9, -565.7],
           [-41.5, 585.7], [-400.7, -184.3], [-214.7, 15.5], [143.3, -131.7], [-568.9, -307.7], [-113.5, 435.3], [191.7, -106.5], [-124.9, 11.6],
           [29.9, 187], [48, 215.9], [355.9, 468.8], [-452.4, -292.1], [-116.4, -517.8], [-213.7, 42.8], [41.2, 186.4], [168.3, -80.1],
           [-616.2, -79.5], [-479.1, 288.3], [188, -163.7], [168.2, 227.7], [145.7, -377.7], [306.3, 379.3], [-82.3, -551.2], [-639.6, -66.4],
           [29.7, 263], [51.8, -232], [566.7, 188.7], [120, 183.2], [-202.3, 3.9], [-632.3, -71.8], [-0.3, -693.8], [375.8, 14.7],
           [584.9, -186.8], [-301.7, -414.5], [-175.1, -109], [-304.8, 80.1], [-429, 14.7], [458.7, 371.2], [131.5, -139.4], [560.4, 320.4],
           [120.9, 114.6], [279.3, 339.7], [-648.4, 74], [-77.7, 473.6], [-265.3, -500.8], [412.6, -292.2], [-23.9, -289.2], [-460.1, 435.3],
           [174.3, -184.1], [-160.8, -110.2], [164.9, 474.3], [-302.7, -25], [-590.3, -65.5], [-95.2, 210], [9.5, 401.1], [-295.9, 433.6],
           [577.9, -212.8], [-227.6, 334.9], [386.9, -112.8], [-187.1, 32.7], [144.2, -61.7], [-214.9, -85.6], [-475, -19.2], [108.7, 365.5],
           [629, 136.5], [165.5, -135.3], [-335.4, -40], [647.8, 154.7], [59.1, 414.8], [95, -534.6], [-613.9, 16.5], [588.3, -35.7],
           [304.3, 232.2], [-8.8, -300.9], [-220.2, -48.6], [-521.4, 188], [-203.4, -216.9], [-199.2, 86.6], [478, 314.4], [-421.6, -16.7],
           [-588.7, -179.8], [139.9, -159.1], [-174, -45.4], [27.4, 130.6], [-576.7, -186.8], [-466.8, -75.2], [-442, -380.9], [89.5, 502.4],
           [-561.2, 294.8], [-412.7, 330], [107.3, 600.3], [199.4, -457.8], [-192.8, -38.2], [146.5, -116.9], [-63.8, 159.9], [-531.5, -136.8],
           [-137.9, -167.7], [277.2, -410], [-188.3, -59], [87.7, 123.5], [12, -180.4], [-332.7, -497.8], [281.1, -160.4], [522.5, 116.8],
           [262.6, -346.9], [453, 431.7], [-413.5, 233], [438.4, -247.1], [296.8, -555.2], [-552.1, -259.9], [-217.5, -8.5], [86.5, -168.4],
           [148.6, 126.8], [-192.2, -106.4], [556.5, 154], [75.1, 82.8], [130.3, -132], [506.4, 79.7], [-172.5, -35.4], [103.8, 115.6],
           [122.3, -149.5], [-352.9, -192.5], [-470.5, -125.3], [-531, 255.6], [-196.5, -4], [-448.3, 171], [477.5, -158.2], [215.9, -51.3],
           [-244.2, -440.4], [-63.5, 167.1], [301.9, 196.9], [152.3, -103.2], [-24.3, 139.6], [-191.1, -85.6], [642.2, 160.6], [-241.9, -7],
           [0.9, 253.7], [-27.7, -611.1], [-131.6, -312], [-573.1, -317.4], [-450.5, -53.2], [-19.1, 141.8], [-161.3, -486.4], [23.2, 278.4],
           [155.6, 502.1], [56.2, 184.1], [-15.5, -338.6], [-481.7, -380], [-75.2, -738.5], [-473.5, -294.6], [-154.2, -82.5], [-207.6, 39.7],
           [-567.1, 28.5], [134.9, -422.8], [321.3, -158.1], [-204.4, -78.9], [135.1, -132.9], [229.2, 621], [413.5, 394.7], [-170.3, -598.8],
           [177.3, -142.2], [321.2, -288.9], [244, 101.6], [-450.5, -57.1], [80.9, 547.2], [190, 70.5], [-553.7, 245.2], [240.7, -711],
           [-190.3, 26.5], [-171.1, -188.1], [73.8, 136.7], [235, -347.5], [-323.3, -466.5], [-435.5, -34.8], [-645.3, -144.2], [384.2, -256.9],
           [-446.8, -179.5], [-435.3, 76.7], [378.9, -484.5], [-259.6, -217.5], [485.2, 301.5], [-482.4, -142], [104.7, -118.3], [-282.3, 610.1],
           [-109.6, -162.9], [370.3, -511.9], [-208.8, 47.2], [105.3, 178.7], [161.2, -53.2], [-139.8, -31.8], [1.5, 124.2], [257, 313.9],
           [-106.1, 30.9], [218.2, 595.9], [584.5, 2.5], [-154.6, 624.4], [-326.5, -362.2], [562.2, -170.7], [271.6, -388.4], [-407.4, 384.8],
           [1.1, -205.3], [247.6, -18.6], [437.6, 47.7], [528.9, -90.6], [-188.7, -90.9], [-199.8, 222], [274.5, 354.1], [-236.7, -110.6],
           [533.4, 443.6], [-205.1, -41.5], [-159.5, -41.9], [-429.9, 116.2], [-487.7, 239.5], [-243, 444.8], [-213.4, -618.7], [-25.9, -305.2],
           [283.7, 287.7], [-149.1, -29.5], [-467.9, -267.5], [365.6, -565.4], [-184.2, -285.5], [177.9, -87.2], [-212.6, -60.7], [-602.2, -177.1],
           [484.1, 397.1], [-102.2, 406], [443.7, 249], [160.8, 636.3], [-259.7, 129.3], [154.3, 612.6], [506.1, -48.4], [-639.8, 218.5],
           [-209.7, -131.1], [408.6, 433.6], [191.4, -140.5], [-235.3, 77.3], [104.9, -245.1], [-325.3, -14.9], [-17, 341.3], [274.4, -153.5],
           [-155.8, 398.6], [-204.4, -47.1], [-189.7, -578.8], [-418.7, -48.6], [-105.9, -520.1], [-340.3, -341.1], [172.5, -77.8], [-194.5, -591.9],
           [564.4, -367.4], [107.7, -160.4], [-195, -39], [74.7, 164.5], [149.4, 459.6], [394.6, -64.9], [-140.2, 466.1], [5.4, 227.7],
           [116.5, -32.8], [-157.4, -17.8], [95.8, 173.2], [-186.3, -74.6], [-555.6, 306.7], [-355.7, -66.6], [-218.8, -31.1], [321.7, -375.9],
           [18.5, -164.5], [66.7, 140.1], [60, 383.5], [-603.8, 74.9], [200.4, 413.5], [418.1, -338.1], [-670.4, 37], [458.6, 441.9],
           [33.9, 159.2], [-166, -45.8], [445.6, -40.4], [-356, 155.9], [-157.8, -76.2], [-283.9, -620.1], [101.3, -145.1], [374.9, 263],
           [-578.8, 238.2], [108.3, 176], [432.3, 286.5], [28.9, 205.8], [-37.3, 358.7], [-33, 350.4], [135.9, 362.4], [-153, 451.1],
           [-441.6, 86.5], [400.9, 217.7], [-217.5, -570.7], [-562.7, -113.7], [-129.1, -108.5], [319.6, -384.1], [501.2, -121.1], [-186.4, -21],
           [150.2, -82.9], [159.9, 165.9], [-10.6, 286.7], [-89.6, 418.8], [345.2, -370.7], [-319.5, 495.9], [-298.5, 83.6], [273.7, 506.8],
           [-167.1, -512], [-607, 225.1], [-202, -43.3], [135.1, -148.3], [-35.6, 487.8], [-241.8, -80.7], [61.1, -145.6], [-24.5, 166.7],
           [-126.4, -284.5], [88.3, -585.1], [-23.2, -243.3], [-292.1, -589.4], [-133.6, -13.7], [115.2, 434.8], [394.1, -42.6], [-647.3, -85.3],
           [151.2, -35.1], [-505.4, 358], [549, 139.1], [187.4, -76], [132.4, 232.5], [-489.3, 78.3], [-382.3, -111.9], [-185, -64.1],
           [640.8, -62.5], [117.4, -401.9], [50.3, 158.8], [-183.8, -25], [-287.9, -216], [297.5, 287.5], [142.5, -428.5], [534.3, -365.1],
           [-107.7, -562.2], [-212.1, 538.1], [-2.6, -439.6], [44.9, 588.9], [142.6, 317.9], [218.1, 438.7], [-250.9, 203.9], [118.8, -52.5],
           [-170.1, -40.9], [-190.5, -430.4], [141.8, 409.7], [-206.3, 211.3], [132, -185.3], [-222.3, -47.3], [108.7, 149.2], [543.8, -233.4],
           [133.6, -167.9], [-205.9, -117], [588.1, 133.5], [-369.7, -586.1], [493, 232.9], [-193.7, -120.3], [388.6, 484.7], [320.9, 279.7],
           [171.7, 73.5], [118.6, -607.3], [-147.5, 537.6], [131, -244.3], [372.8, 331.3], [-169, -13.9], [166.7, -116.2], [98.3, 142.5],
           [-464.4, -261.9], [305.7, -0.3], [350.9, -584.9], [-175.8, -129.8], [-406, -28.9], [-34.8, -548.1], [146.8, 359.2], [272.5, 17.3],
           [-347.2, 11.2], [-214.6, -94.2], [-481.5, 167.4], [-194.5, -162.6], [-224.3, -53.1], [154.4, -630]]
      - label: "Faint star, each of 12 Euclid exposures"
        style: points
        points:
          [[251.7, 241.5], [250.1, 263.9], [250.5, 262.7], [233.5, 268.2], [245.2, 269.7], [243.1, 264.9], [235.6, 270.9], [259.3, 273.8],
           [245.2, 272.9], [239.4, 261.9], [236, 271.4], [244.1, 271.2]]
      - label: "Forecast place of the far star"
        style: points
        points:
          [[277, 232]]
      - label: "Near star (the lens)"
        style: points
        points:
          [[0, 0]]
reproduce:
  command: "cd findings/code/ogle3-ulens-0303-lens-and-source-resolved && python3 luck_test.py control_star_neighbours.csv && python3 weigh_lens.py"
  files:
    - path: findings/code/ogle3-ulens-0303-lens-and-source-resolved/sky_offsets.csv
      label: The numbers in the chart
    - path: findings/code/ogle3-ulens-0303-lens-and-source-resolved/luck_test.py
      label: "Lucky-match counts (seconds)"
    - path: findings/code/ogle3-ulens-0303-lens-and-source-resolved/weigh_lens.py
      label: "Weight from the published flare length and the measured motion"
    - path: findings/code/ogle3-ulens-0303-lens-and-source-resolved/fetch_euclid.py
      label: "Cuts the spot out of the public Euclid files"
    - path: findings/code/ogle3-ulens-0303-lens-and-source-resolved/euclid_urls.txt
      label: "The 16 Euclid files"
    - path: findings/code/ogle3-ulens-0303-lens-and-source-resolved/euclid_scene.py
      label: "Star shape, joint fit and blind neighbour search"
    - path: findings/code/ogle3-ulens-0303-lens-and-source-resolved/far_star_by_exposure.csv
      label: "The faint star in each exposure"
    - path: findings/code/ogle3-ulens-0303-lens-and-source-resolved/control_star_neighbours.csv
      label: "Neighbours of 509 ordinary stars"
    - path: findings/code/ogle3-ulens-0303-lens-and-source-resolved/weight_from_gravity.csv
      label: "Weights with the far star's brightness from Euclid"
    - path: findings/code/ogle3-ulens-0303-lens-and-source-resolved/fake_flares_weight_test.csv
      label: "Weights returned for 98 fake flares of a 0.37 Sun lens"
    - path: findings/code/ogle3-ulens-0303-lens-and-source-resolved/stars_on_old_flares.csv
      label: "The 90 nearby stars that stood on an old flare (98 matches)"
  repo: null
  data_inputs: "Euclid Q2 VIS exposures (IRSA, 10.26131/IRSA661); Gaia DR3 and DR4; VIRAC2; OGLE-III event catalogue (Wyrzykowski et al. 2015)"
links:
  - label: "Star Hunter report 236, with pictures and tables"
    url: "https://starhunter.fun/result/236"
credit:
  observed_by: "Euclid (ESA); Gaia (ESA, DPAC); OGLE-III (Las Campanas)"
  measured_by: "Event: Wyrzykowski et al. 2015; Euclid positions and weights: Derek Gathright with Claude"
  found_by: "The event was found by OGLE (Wyrzykowski et al. 2015). Derek Gathright (@derek), with Claude (Anthropic), matched the red dwarf and the faint star in a Star Hunter darklens hunt"
data:
  survey: "Euclid, Gaia, OGLE-III"
  release: "Euclid Q2; Gaia DR4; OGLE-III bulge event catalogue 2001-2009"
  usage_rules: "Public archives; acknowledgements below. The OGLE-III brightness points used for the weight are not reproduced here"
known_check:
  date: "2026-12-31"
  sources:
    - "Skydex: every finding searched for the Gaia and OGLE names; none appears"
    - "SIMBAD (mirror): nothing within 3 arcsec"
    - "arXiv 2511.03307 and the list behind arXiv 2606.25883: the event is listed, with no separate lens and source"
    - "Keck NIRC2, Gemini, ESO and MAST archives: no other sharp image found"
    - "Web searches: no work on this lens found"
  result: "The event and the red dwarf are both catalogued. No report that the dwarf is the lens, or of a separate far star, was found."
reported_to: "Star Hunter report 236 (https://starhunter.fun/result/236); no astronomical authority yet"
---

## Plain-language summary
Gravity bends light, so a star passing in front of another can make it flare. A red dwarf seems to have done this in 2007, and a sharp picture from 2025 shows a faint star close to where the far one should be by now.

## Introduction
Years after a flare the two stars drift apart, and seeing both lets the lens be weighed. We ran nearby fast Gaia stars back to 18,117 published flare listings (1993 to 2018). Of 90 that stood on a flare, this was the only one of the six fastest with public Euclid pictures.

## Methods
We wrote down the far star's expected place from typical bulge motions before opening the pictures. We then fitted 12 Euclid exposures together with a star shape measured on the same detector piece, and ran the same blind search on 509 ordinary stars. Standing on a flare proves nothing alone: random stars do so as often.

## Results
The faint star appears in every exposure. If it is the far star, the pair part at 20.3 +/- 0.3 mas per year and its own motion is ordinary for the bulge.

| Weight of the lens | Suns |
| --- | --- |
| From its light | 0.37 (0.33 to 0.44) |
| Gravity, published flare length | 0.26 (0.15 to 0.43) |
| Gravity, far star's brightness from Euclid | 0.77 to 0.96, four fits |

## Discussion
The last row disagrees with the first. Fake flares from a 0.37 Sun lens came out that heavy in 4 of 98 trials. The dwarf may hide a companion, the old flare record may be imperfect, or this may not be the magnified star: another neighbour, 344 mas to the south-west, matches the published blend better, though it would need an unrelated lens. We leave out the OGLE brightness points.

A second sharp picture would settle it: the gap should grow by 20 mas a year, with the faint star moving about 5 mas west and 3 mas south each year. OGLE's 2007 difference images could also place the flare.

## Acknowledgements
This work has made use of the Quick Release 2 (Q2) data from the Euclid mission of the European Space Agency (ESA). This research has made use of the NASA/IPAC Infrared Science Archive, which is funded by NASA and operated by Caltech. This work has made use of data from ESA's Gaia mission, processed by DPAC.
