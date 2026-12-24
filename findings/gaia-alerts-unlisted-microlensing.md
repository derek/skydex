---
id: gaia-alerts-unlisted-microlensing
name: "Gaia22egv (AT 2022yoc)"
batch_count: 34
short_description: "34 stars that brightened once like a gravitational lens, in Gaia alerts nobody had labelled as lensing"
claim: "Thirty-four candidate microlensing events that peaked between December 2019 and October 2024, found by fitting 5,052 Gaia Science Alerts issued since January 2020. Fifteen are also seen by ZTF with matching shape and matching g and r rises; 19 rest on Gaia alone. Each brightening was a public Gaia alert, but neither the alert comments nor any lensing list we checked calls these events microlensing."
claim_type: "candidates: new classification of public alerts"
kind: microlensing-candidates
uat:
  - "Gravitational microlensing"
  - "Time domain astronomy"
  - "Transient detection"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/gaia-alerts-unlisted-microlensing/cutout.webp"
  cutout_label: "Pan-STARRS colour, normal brightness (N up, E left)"
  fov_arcsec: 45
  survey: auto
  blink_surveys: ["ps1"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 319.466490
  dec_deg: 48.244090
  epoch_mjd: null
identifiers:
  - "Gaia DR3 4316141111168093184"
  - "Gaia23bae"
  - "AT2023cuk"
  - "Gaia DR4 544812100373432832"
  - "Gaia23cvq"
  - "AT2023tuk"
  - "Gaia DR4 2164886477528285056"
  - "Gaia22egv"
  - "AT2022yoc"
  - "Gaia DR4 2189995818415350400"
  - "Gaia24aup"
  - "AT2024dyc"
  - "Gaia DR4 2031796161262682624"
  - "Gaia23crp"
  - "AT2023tvg"
  - "Gaia DR4 896581127486281728"
  - "Gaia24cru"
  - "AT2024wxp"
  - "Gaia DR4 2032640178198474368"
  - "Gaia22bbj"
  - "AT2022ffs"
  - "Gaia DR4 4105665036201258112"
  - "Gaia24ctf"
  - "AT2024soo"
  - "Gaia DR4 4516637193890592640"
  - "Gaia24bne"
  - "AT2024lgp"
  - "Gaia DR4 3414459864578787328"
  - "Gaia23dau"
  - "AT2023xfu"
  - "Gaia DR4 2191244416944284544"
  - "Gaia21ajp"
  - "AT2021azh"
  - "Gaia DR4 6033610361399522304"
  - "Gaia22bip"
  - "AT2022guw"
  - "Gaia DR4 4119845124112640768"
  - "Gaia22dth"
  - "AT2022trj"
  - "Gaia DR4 4114432606350417152"
  - "Gaia23bof"
  - "AT2023gbx"
  - "Gaia DR4 4066100828269639040"
  - "Gaia22eek"
  - "AT2022xjx"
  - "Gaia DR4 6736755434703100032"
  - "Gaia22buv"
  - "AT2022jqp"
  - "Gaia DR4 4046236948112467456"
  - "Gaia20ayb"
  - "AT2020dez"
  - "Gaia DR4 4046425475704341376"
  - "Gaia20ayc"
  - "AT2020dfa"
  - "Gaia DR4 5999070101276811776"
  - "Gaia22eel"
  - "AT2022xjy"
  - "Gaia DR4 5888593681204694400"
  - "Gaia22btd"
  - "AT2022jez"
  - "Gaia DR4 5338091706902142336"
  - "Gaia23bsn"
  - "AT2023hto"
  - "Gaia DR4 5337195884093851648"
  - "Gaia23cuq"
  - "AT2023ura"
  - "Gaia DR4 5857966544270750464"
  - "Gaia23cvx"
  - "AT2023uze"
  - "Gaia DR4 5351302618286048896"
  - "Gaia22axj"
  - "AT2022erh"
  - "Gaia DR4 5942394773681655296"
  - "Gaia20diu"
  - "AT2020qba"
  - "Gaia DR4 5239445005422816384"
  - "Gaia20ekw"
  - "AT2020txm"
  - "Gaia DR4 5957945995617793536"
  - "Gaia20epr"
  - "AT2020uxd"
  - "Gaia DR4 4265984757924390528"
  - "Gaia20fju"
  - "AT2020aavp"
  - "Gaia DR4 5342910694579122560"
  - "Gaia21bqa"
  - "AT2021htx"
  - "Gaia DR4 5871595776855984768"
  - "Gaia21cvu"
  - "AT2021qda"
  - "Gaia DR4 5853506203588743552"
  - "Gaia21dcp"
  - "AT2021rsx"
  - "Gaia DR4 4123935788404867712"
  - "Gaia21ekr"
  - "AT2021aaji"
  - "Gaia DR4 5861826620388772352"
  - "Gaia22acc"
  - "AT2022dn"
  - "Gaia DR4 5795327465597774464"
  - "Gaia22aix"
  - "AT2022aqn"
summary_rows:
  - label: alerts fitted
    value: "5,052"
    dim: "of 16,255 issued since January 2020"
  - label: new candidates
    value: "34"
    dim: "13 strong, 15 good (Gaia only), 6 medium"
  - label: already on lens lists
    value: "24"
    dim: "passed the same rules; a check of the method"
  - label: ordinary-variable alerts that pass
    value: "1 of 2,096"
    dim: "against 52 of 2,353 with no suggested type"
  - label: upside-down light curves that pass
    value: "1 of 4,776"
    dim: "a luck test"
  - label: lead star, Gaia22egv
    value: "2.5 mag rise, peak 8 Jan 2023"
    dim: "tE 68 +/- 2 d, piE 0.26 +/- 0.03, unblended"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Brightness (1 = normal)"
    invert_y: false
    series:
      - label: "Gaia G"
        color: "#1b2a49"
        style: points
        points: [[2021.2539, 1.004], [2021.3288, 1.004], [2021.4225, 0.999], [2021.5807, 0.981], [2021.6975, 0.99], [2021.7385, 1.037], [2021.8486, 0.995], [2021.9117, 0.999], [2022.0005, 1.013], [2022.1007, 0.999], [2022.1683, 0.99], [2022.2889, 1.027], [2022.3693, 1.056], [2022.4549, 1.042], [2022.5602, 1.132], [2022.6116, 1.096], [2022.729, 1.191], [2022.7719, 1.27], [2022.8788, 1.614], [2022.9481, 2.778], [2023.0321, 8.429], [2023.1407, 1.802], [2023.2066, 1.355], [2023.4868, 1.047], [2023.5965, 1.106], [2023.6425, 1.027], [2023.7592, 1.018], [2024.0644, 0.977]]
      - label: "ZTF g (3-day medians)"
        color: "#2a9d4a"
        style: points
        points: [[2021.2539, 1.112], [2021.2813, 1.19], [2021.2894, 1.058], [2021.2949, 1.27], [2021.3031, 0.882], [2021.3359, 1.459], [2021.3414, 1.012], [2021.3551, 0.922], [2021.3606, 1.155], [2021.3687, 0.965], [2021.388, 0.91], [2021.4194, 0.985], [2021.4248, 0.918], [2021.4345, 0.944], [2021.444, 0.928], [2021.4495, 1.073], [2021.4591, 1.02], [2021.4672, 1.032], [2021.4726, 1.0], [2021.4918, 0.786], [2021.4974, 1.084], [2021.511, 1.063], [2021.5165, 0.894], [2021.5221, 0.92], [2021.5329, 1.003], [2021.541, 0.978], [2021.5737, 0.989], [2021.582, 0.939], [2021.5902, 0.99], [2021.6041, 0.962], [2021.6149, 0.926], [2021.623, 1.08], [2021.6557, 0.99], [2021.6722, 0.98], [2021.6803, 0.973], [2021.686, 1.075], [2021.6968, 1.191], [2021.7052, 0.869], [2021.7271, 0.839], [2021.746, 0.982], [2021.7515, 1.007], [2021.7737, 1.853], [2021.787, 1.265], [2021.7925, 0.929], [2021.809, 0.748], [2021.828, 1.015], [2021.8362, 0.913], [2021.8445, 0.966], [2021.8527, 1.0], [2021.861, 1.098], [2021.8664, 1.209], [2021.9184, 0.973], [2022.3216, 0.922], [2022.3298, 0.849], [2022.3353, 0.953], [2022.3955, 1.068], [2022.4037, 1.043], [2022.4145, 0.95], [2022.4256, 0.972], [2022.4337, 0.907], [2022.4448, 0.911], [2022.4584, 0.785], [2022.4693, 1.01], [2022.4802, 1.104], [2022.4857, 0.979], [2022.494, 1.097], [2022.5049, 1.141], [2022.5104, 1.068], [2022.5185, 1.015], [2022.5242, 0.969], [2022.5595, 1.004], [2022.584, 1.08], [2022.5895, 1.139], [2022.5979, 1.219], [2022.606, 1.225], [2022.6172, 1.172], [2022.6253, 1.083], [2022.6415, 0.978], [2022.6497, 1.098], [2022.6551, 1.093], [2022.6662, 1.192], [2022.6716, 1.14], [2022.7041, 1.149], [2022.7145, 1.246], [2022.7235, 1.101], [2022.7318, 1.219], [2022.7398, 1.206], [2022.7483, 1.298], [2022.7564, 1.116], [2022.7713, 1.415], [2022.7808, 1.327], [2022.7861, 1.18], [2022.7974, 1.261], [2022.8055, 1.348], [2022.8192, 1.363], [2022.8287, 1.446], [2022.863, 1.836], [2022.8711, 1.793], [2022.8874, 1.753], [2022.8957, 1.637], [2022.912, 2.043], [2022.937, 2.15], [2022.9588, 3.275], [2022.9724, 4.158], [2022.9778, 4.257], [2023.0161, 9.813], [2023.2498, 1.272], [2023.2744, 1.101], [2023.2881, 1.352], [2023.3291, 1.003], [2023.3647, 1.041], [2023.3756, 1.164], [2023.3837, 1.176], [2023.4002, 1.006], [2023.4222, 1.253], [2023.4331, 0.999], [2023.4467, 1.118], [2023.4522, 1.006], [2023.4605, 1.048], [2023.4686, 1.169], [2023.4796, 1.027], [2023.4877, 0.91], [2023.515, 1.029], [2023.5204, 1.007], [2023.5288, 1.041], [2023.5369, 0.921], [2023.5453, 0.985], [2023.5559, 0.954], [2023.5617, 1.089], [2023.567, 0.925], [2023.589, 0.943], [2023.597, 0.932], [2023.6109, 1.135], [2023.6189, 0.987], [2023.6521, 1.188], [2023.66, 0.82], [2023.6763, 1.089], [2023.6847, 1.127], [2023.6927, 1.021], [2023.7102, 0.851], [2023.7173, 1.14], [2023.7283, 0.893], [2023.7346, 1.044], [2023.7411, 1.244], [2023.7582, 0.958], [2023.7692, 0.979], [2023.7748, 1.065], [2023.7911, 0.923], [2023.8003, 1.089], [2023.8347, 0.827], [2023.8403, 0.949], [2023.8457, 1.112], [2023.8594, 0.981], [2023.865, 0.887], [2023.8842, 1.374], [2023.9445, 1.022], [2024.0017, 1.052], [2024.2545, 1.364], [2024.3229, 0.977], [2024.3339, 0.89], [2024.3393, 0.85], [2024.3722, 0.935], [2024.3832, 1.186], [2024.3996, 1.146], [2024.4105, 0.993], [2024.4188, 0.914], [2024.4462, 0.913], [2024.4543, 0.933], [2024.4625, 0.867], [2024.5227, 1.063], [2024.5335, 1.092], [2024.5473, 0.954], [2024.5608, 0.94], [2024.5745, 0.787], [2024.58, 0.885], [2024.5882, 0.879], [2024.5964, 0.974], [2024.6046, 1.144], [2024.6538, 1.024], [2024.662, 1.026], [2024.6701, 1.09], [2024.6784, 1.144], [2024.6866, 1.044], [2024.6947, 0.908], [2024.717, 1.392], [2024.7359, 0.942], [2024.741, 0.888], [2024.7713, 1.117], [2024.7766, 1.163], [2024.7849, 1.043], [2024.8043, 0.917], [2024.8096, 0.877], [2024.8204, 1.052], [2024.8341, 0.999], [2024.8452, 0.961], [2024.8615, 0.953], [2024.8833, 1.009], [2024.9381, 0.84], [2024.9708, 1.072], [2024.9982, 0.941], [2025.0037, 1.08]]
      - label: "ZTF r (3-day medians)"
        color: "#d1495b"
        style: points
        points: [[2021.2484, 1.074], [2021.2539, 1.016], [2021.2702, 1.033], [2021.2784, 1.014], [2021.2895, 0.984], [2021.295, 0.963], [2021.3032, 0.947], [2021.3276, 1.127], [2021.336, 0.986], [2021.3442, 0.997], [2021.355, 1.009], [2021.3605, 0.985], [2021.3688, 0.922], [2021.3798, 1.005], [2021.3878, 0.983], [2021.3961, 0.971], [2021.4044, 1.066], [2021.4099, 0.999], [2021.4193, 1.01], [2021.4263, 0.976], [2021.4344, 0.967], [2021.444, 1.018], [2021.4494, 1.0], [2021.4591, 0.988], [2021.4672, 0.963], [2021.4834, 1.007], [2021.4919, 1.033], [2021.4973, 0.991], [2021.5111, 1.003], [2021.5164, 1.015], [2021.5221, 1.03], [2021.5357, 1.043], [2021.5411, 0.968], [2021.5494, 0.993], [2021.5575, 1.035], [2021.5684, 1.01], [2021.5738, 0.989], [2021.5848, 1.005], [2021.5903, 0.985], [2021.6175, 1.036], [2021.6231, 0.996], [2021.6366, 1.001], [2021.645, 1.159], [2021.6558, 0.986], [2021.6722, 1.022], [2021.6804, 1.019], [2021.6885, 0.975], [2021.6967, 0.947], [2021.7052, 0.938], [2021.7161, 1.006], [2021.7213, 0.97], [2021.7268, 0.932], [2021.7405, 1.055], [2021.7461, 1.018], [2021.7542, 1.018], [2021.787, 1.059], [2021.7927, 1.029], [2021.8278, 0.997], [2021.8363, 1.006], [2021.8444, 0.991], [2021.8525, 1.042], [2021.8608, 0.985], [2021.8662, 1.034], [2021.8828, 1.054], [2022.256, 1.03], [2022.2642, 1.049], [2022.2696, 1.071], [2022.2859, 0.954], [2022.2943, 1.049], [2022.3025, 1.039], [2022.3134, 0.833], [2022.3297, 1.02], [2022.3352, 1.094], [2022.3516, 1.057], [2022.3599, 1.04], [2022.3681, 1.095], [2022.379, 1.062], [2022.3872, 1.04], [2022.3954, 1.017], [2022.4036, 1.061], [2022.4146, 1.052], [2022.4201, 1.02], [2022.4255, 1.089], [2022.4365, 1.073], [2022.4446, 0.983], [2022.4582, 1.132], [2022.4692, 1.05], [2022.4801, 1.062], [2022.4912, 1.078], [2022.5048, 1.061], [2022.5102, 1.05], [2022.5294, 1.137], [2022.535, 1.106], [2022.5432, 1.068], [2022.5541, 1.093], [2022.5594, 1.063], [2022.5678, 1.075], [2022.5757, 1.057], [2022.5897, 1.053], [2022.5978, 1.094], [2022.606, 1.1], [2022.6169, 1.173], [2022.625, 1.134], [2022.6334, 1.186], [2022.6414, 1.129], [2022.6495, 1.131], [2022.6605, 1.145], [2022.6662, 1.188], [2022.6745, 1.128], [2022.7181, 1.213], [2022.7236, 1.176], [2022.7317, 1.249], [2022.7397, 1.202], [2022.7481, 1.199], [2022.759, 1.226], [2022.7645, 1.261], [2022.7795, 1.259], [2022.7863, 1.285], [2022.7946, 1.292], [2022.8054, 1.297], [2022.8136, 1.385], [2022.822, 1.461], [2022.8299, 1.419], [2022.8628, 1.568], [2022.8713, 1.597], [2022.8792, 1.669], [2022.8874, 1.672], [2022.8957, 1.831], [2022.9038, 1.88], [2022.9121, 2.077], [2022.9369, 2.488], [2022.9423, 2.662], [2022.9587, 3.132], [2022.9779, 4.305], [2023.0162, 9.712], [2023.2497, 1.201], [2023.2743, 1.217], [2023.288, 1.164], [2023.329, 1.029], [2023.3509, 1.018], [2023.3646, 1.109], [2023.3756, 1.105], [2023.3839, 1.107], [2023.4001, 1.122], [2023.4221, 1.072], [2023.433, 1.117], [2023.4468, 1.05], [2023.4523, 1.118], [2023.4605, 1.088], [2023.4687, 1.073], [2023.4797, 1.042], [2023.4878, 1.097], [2023.4933, 1.065], [2023.5151, 1.062], [2023.5207, 1.049], [2023.5288, 1.062], [2023.537, 1.063], [2023.5533, 1.055], [2023.5617, 1.06], [2023.567, 1.044], [2023.5781, 1.089], [2023.5887, 1.006], [2023.5973, 0.996], [2023.6108, 1.048], [2023.6165, 1.044], [2023.6518, 1.02], [2023.6599, 1.099], [2023.679, 1.022], [2023.6847, 1.017], [2023.6928, 1.012], [2023.7007, 1.038], [2023.709, 1.03], [2023.7175, 1.059], [2023.7281, 1.038], [2023.7328, 1.052], [2023.7419, 1.066], [2023.7583, 1.084], [2023.7693, 1.051], [2023.7746, 0.996], [2023.7855, 1.095], [2023.791, 0.993], [2023.7992, 1.045], [2023.813, 0.96], [2023.8212, 1.023], [2023.8347, 1.047], [2023.8403, 0.982], [2023.8456, 1.053], [2023.8568, 1.011], [2023.8649, 0.996], [2023.8703, 1.078], [2023.9278, 1.033], [2023.939, 0.868], [2023.9443, 1.011], [2024.2354, 0.961], [2024.2546, 0.972], [2024.3231, 0.99], [2024.3339, 1.044], [2024.3394, 0.962], [2024.3722, 1.054], [2024.383, 0.965], [2024.3994, 1.035], [2024.4077, 1.006], [2024.4186, 0.996], [2024.4404, 0.97], [2024.446, 1.046], [2024.4543, 1.031], [2024.4623, 1.056], [2024.4733, 0.979], [2024.4788, 1.059], [2024.4897, 1.006], [2024.5172, 0.956], [2024.5226, 1.0], [2024.5309, 0.977], [2024.5416, 1.093], [2024.5472, 1.04], [2024.5526, 1.002], [2024.5611, 1.083], [2024.5718, 1.002], [2024.5798, 1.007], [2024.5881, 1.009], [2024.5964, 1.002], [2024.6045, 1.016], [2024.621, 0.986], [2024.6291, 0.967], [2024.64, 1.021], [2024.6454, 1.018], [2024.6536, 1.032], [2024.6619, 0.996], [2024.6703, 0.982], [2024.6785, 0.996], [2024.6893, 0.987], [2024.6949, 1.024], [2024.7002, 1.012], [2024.7083, 0.956], [2024.7165, 0.993], [2024.7358, 1.047], [2024.7465, 1.071], [2024.7711, 1.02], [2024.7781, 0.991], [2024.7848, 1.012], [2024.7908, 1.005], [2024.8014, 0.97], [2024.8095, 0.971], [2024.815, 1.042], [2024.845, 1.02], [2024.8587, 1.015], [2024.8668, 1.042], [2024.8724, 1.127], [2024.886, 0.988], [2024.8915, 1.017], [2024.8998, 1.056], [2024.9245, 1.028], [2024.9326, 1.045], [2024.938, 1.072], [2024.9573, 1.055], [2024.9654, 0.972], [2024.9709, 1.021], [2024.9984, 0.931], [2025.0065, 1.059]]
      - label: "Lens curve"
        color: "#E08A00"
        style: line
        points: [[2021.232, 1.001], [2021.2731, 1.001], [2021.3142, 1.001], [2021.3552, 1.001], [2021.3963, 1.001], [2021.4374, 1.001], [2021.4784, 1.002], [2021.5195, 1.002], [2021.5606, 1.002], [2021.6016, 1.002], [2021.6427, 1.002], [2021.6838, 1.002], [2021.7248, 1.002], [2021.7659, 1.003], [2021.807, 1.003], [2021.848, 1.003], [2021.8891, 1.004], [2021.9302, 1.005], [2021.9713, 1.006], [2022.0123, 1.007], [2022.0534, 1.008], [2022.0945, 1.01], [2022.1355, 1.013], [2022.1766, 1.016], [2022.2177, 1.02], [2022.2587, 1.025], [2022.2998, 1.031], [2022.3409, 1.038], [2022.3819, 1.046], [2022.423, 1.054], [2022.4641, 1.063], [2022.5051, 1.073], [2022.5462, 1.085], [2022.5873, 1.1], [2022.6283, 1.118], [2022.6694, 1.142], [2022.7105, 1.177], [2022.7379, 1.208], [2022.7433, 1.215], [2022.7488, 1.223], [2022.7543, 1.231], [2022.7598, 1.24], [2022.7652, 1.249], [2022.7707, 1.259], [2022.7762, 1.269], [2022.7817, 1.28], [2022.7871, 1.292], [2022.7926, 1.304], [2022.7981, 1.318], [2022.8036, 1.332], [2022.809, 1.347], [2022.8145, 1.363], [2022.82, 1.38], [2022.8255, 1.399], [2022.8309, 1.419], [2022.8364, 1.44], [2022.8419, 1.463], [2022.8474, 1.488], [2022.8528, 1.515], [2022.8583, 1.544], [2022.8638, 1.576], [2022.8693, 1.61], [2022.8747, 1.648], [2022.8802, 1.689], [2022.8857, 1.733], [2022.8912, 1.782], [2022.8966, 1.836], [2022.9021, 1.896], [2022.9076, 1.961], [2022.9131, 2.035], [2022.9185, 2.116], [2022.924, 2.207], [2022.9295, 2.31], [2022.935, 2.426], [2022.9405, 2.559], [2022.9459, 2.71], [2022.9514, 2.884], [2022.9569, 3.087], [2022.9624, 3.325], [2022.9678, 3.606], [2022.9733, 3.942], [2022.9788, 4.347], [2022.9843, 4.842], [2022.9897, 5.449], [2022.9952, 6.195], [2023.0007, 7.097], [2023.0062, 8.128], [2023.0116, 9.147], [2023.0171, 9.837], [2023.0226, 9.847], [2023.0281, 9.168], [2023.0335, 8.141], [2023.039, 7.094], [2023.0445, 6.175], [2023.05, 5.415], [2023.0554, 4.797], [2023.0609, 4.295], [2023.0664, 3.883], [2023.0719, 3.543], [2023.0773, 3.258], [2023.0828, 3.018], [2023.0883, 2.813], [2023.0938, 2.638], [2023.0992, 2.485], [2023.1047, 2.352], [2023.1102, 2.236], [2023.1157, 2.133], [2023.1211, 2.042], [2023.1266, 1.96], [2023.1321, 1.887], [2023.1376, 1.822], [2023.1431, 1.763], [2023.1485, 1.71], [2023.154, 1.661], [2023.1595, 1.617], [2023.165, 1.577], [2023.1704, 1.54], [2023.1759, 1.507], [2023.1814, 1.476], [2023.1869, 1.448], [2023.1923, 1.421], [2023.1978, 1.397], [2023.2033, 1.375], [2023.2088, 1.355], [2023.2142, 1.335], [2023.2197, 1.318], [2023.2252, 1.301], [2023.2307, 1.286], [2023.2361, 1.272], [2023.2416, 1.258], [2023.2471, 1.246], [2023.2526, 1.234], [2023.258, 1.224], [2023.2635, 1.213], [2023.269, 1.204], [2023.2745, 1.195], [2023.2799, 1.187], [2023.2854, 1.179], [2023.2909, 1.171], [2023.2964, 1.165], [2023.3018, 1.158], [2023.3073, 1.152], [2023.3128, 1.146], [2023.3539, 1.112], [2023.3949, 1.089], [2023.436, 1.072], [2023.4771, 1.061], [2023.5181, 1.052], [2023.5592, 1.046], [2023.6003, 1.04], [2023.6413, 1.035], [2023.6824, 1.031], [2023.7235, 1.027], [2023.7645, 1.023], [2023.8056, 1.02], [2023.8467, 1.016], [2023.8877, 1.013], [2023.9288, 1.011], [2023.9699, 1.009], [2024.011, 1.007], [2024.052, 1.006], [2024.0931, 1.005], [2024.1342, 1.004], [2024.1752, 1.003], [2024.2163, 1.003], [2024.2574, 1.003], [2024.2984, 1.002], [2024.3395, 1.002], [2024.3806, 1.002], [2024.4216, 1.002], [2024.4627, 1.002], [2024.5038, 1.001], [2024.5448, 1.001], [2024.5859, 1.001], [2024.627, 1.001], [2024.668, 1.001], [2024.7091, 1.001], [2024.7502, 1.001], [2024.7912, 1.001], [2024.8323, 1.001], [2024.8734, 1.001], [2024.9144, 1.001], [2024.9555, 1.001], [2024.9966, 1.001], [2025.0376, 1.0]]
reproduce:
  command: "python3 findings/code/gaia-alerts-unlisted-microlensing/check_candidates.py"
  files:
    - path: findings/code/gaia-alerts-unlisted-microlensing/check_candidates.py
      label: "Refits all 34 candidates from the attached light curves"
    - path: findings/code/gaia-alerts-unlisted-microlensing/select_candidates.py
      label: "The two selection rules, applied to the fit table"
    - path: findings/code/gaia-alerts-unlisted-microlensing/fit.py
      label: "Lens, lopsided and flare fits to a Gaia alert light curve"
    - path: findings/code/gaia-alerts-unlisted-microlensing/zfit.py
      label: "The same for ZTF light curves, with separate g and r rises"
    - path: findings/code/gaia-alerts-unlisted-microlensing/joint.py
      label: "Joint Gaia and ZTF fits, with and without Earth's motion"
    - path: findings/code/gaia-alerts-unlisted-microlensing/flip.py
      label: "Control: the same Gaia fits with the light curves upside down"
    - path: findings/code/gaia-alerts-unlisted-microlensing/new_lens_candidates.csv
      label: "The 34 candidates: positions, dates, fits, grades and Gaia numbers"
    - path: findings/code/gaia-alerts-unlisted-microlensing/all_that_passed.csv
      label: "Every alert that passed a rule, with what it turned out to be"
    - path: findings/code/gaia-alerts-unlisted-microlensing/gaia_fits.csv
      label: "Fit numbers for all 5,052 alerts tested"
    - path: findings/code/gaia-alerts-unlisted-microlensing/gaia_light_curves.csv
      label: "Gaia light curves of the 34"
    - path: findings/code/gaia-alerts-unlisted-microlensing/ztf_light_curves.csv
      label: "ZTF g and r light curves of the 15 that ZTF covers"
  repo: null
  data_inputs: "Gaia Science Alerts list and light curves (gsaweb.ast.cam.ac.uk); ZTF DR24 light curves (SNAD); Gaia DR4 source table (ESA)"
credit:
  observed_by: "Gaia (ESA, DPAC, Gaia Science Alerts); Zwicky Transient Facility"
  measured_by: "Gaia Science Alerts and ZTF photometry; Derek Gathright with Claude (fits and checks)"
  found_by: "Each brightening was found and published by Gaia Science Alerts. Derek Gathright (@derek), with Claude (Anthropic), identified them as microlensing candidates in a Star Hunter darklens hunt"
data:
  survey: "Gaia Science Alerts, ZTF, Gaia"
  release: "Gaia alerts as of 24 December 2026 (light curves to January 2025); ZTF DR24; Gaia DR4"
  usage_rules: "Public data; credit ESA Gaia, DPAC and the Photometric Science Alerts Team, and ZTF"
known_check:
  date: "2026-12-24"
  sources:
    - "Gaia alert list: all 34 are in it; none has a class or comment that mentions lensing"
    - "OGLE EWS (2019, 2022 to 2026) and KMTNet (2019 to 2026), 29,678 events: no match within 3 arcsec. OGLE did not observe for most of 2020 to 2022"
    - "Zhai et al. 2025 (arXiv 2311.18627), 209 ZTF events; Medford et al. 2023; Rodriguez et al. 2022: no match"
    - "Wicker et al. 2026 (arXiv 2611.24561) searched the Gaia alerts, but only those issued before 20 January 2020"
    - "Gaia DR4 vari_microlensing (data to January 2020): no match"
    - "VSX, via VizieR: none of the 34 listed within 5 arcsec"
    - "ALeRCE lists the lead as ZTF22abnregr, with no lensing class shown"
    - "Skydex, all findings searched for the 34 names: none. Web search for the three lead names: no paper"
    - "Couldn't check: SIMBAD, TNS classifications, MOA, the Microlensing Observing Platform"
  result: "All 34 brightenings were public alerts. No earlier microlensing identification was found."
reported_to: "Star Hunter report 185 (https://starhunter.fun/result/185); no astronomical authority yet"
---

## Plain-language summary
When something dim drifts in front of a far star, its gravity makes the star look brighter for some weeks, once, evenly, and in every colour. The Gaia satellite announced each of these 34 brightenings without saying what caused them, and they have the shape a gravitational lens makes.

## Introduction
[Wicker et al.](https://arxiv.org/abs/2611.24561) searched Gaia's alerts for lensing only up to January 2020, leaving 16,028 later ones. [Zhai et al.](https://arxiv.org/abs/2311.18627) covered ZTF to March 2023.

## Methods
We fitted 5,052 later alerts with a single-lens curve, a lopsided curve and a flare curve. Candidates needed a flat record, one symmetric peak and points on both sides, or a looser Gaia fit plus the same peak in ZTF with equal g and r rises. As controls we ran the same rule on alerts described as other kinds of variable, and on upside-down light curves.

## Results
The Gaia rule passed 52 of 2,353 alerts with no suggested type, 1 of 2,096 described as other variables, and 1 of 4,776 upside-down curves. Together the two rules also recovered 24 events already on lens lists.

| Alert | G | Peak | Rise (mag) | tE (days) | piE |
| --- | --- | --- | --- | --- | --- |
| Gaia22egv | 18.8 | 2023-01-08 | 2.50 | 68 ± 2 | 0.26 ± 0.03 |
| Gaia23bae | 18.0 | 2023-04-21 | 2.82 | 71 ± 1 | 0.10 ± 0.02 |
| Gaia23cvq | 20.0 | 2023-10-09 | 2.08 | 80 ± 6 | 0.34 ± 0.04 |
| Gaia23crp | 18.6 | 2023-11-14 | 0.76 | 114 ± 14 | 0.20 ± 0.03 |

These four show Earth's orbital motion in the curve. For three of them, allowing for it brings the light of the lens and neighbours to about zero. That is what a faint lens would give. ZTF was not used in the Gaia rule. For passing events it covers, the ZTF peak was within 25% of the height predicted from Gaia alone in 32 of 42.

## Discussion
No spectra were checked, so a few candidates may be unusual variables. Six are graded medium because Gaia DR4 marks the star as variable. The 19 seen only by Gaia have 5 to 12 bright visits each. For many events tE trades off against blended light, so tE is uncertain. No lens mass is measured. We left out 13 weaker cases, listed in the table. Spectra now, showing ordinary stars, and Gaia DR5 astrometry of the brighter ones would settle the question.
