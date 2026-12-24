---
id: euclid-j042340-450133-double-nucleus-merger-redshift
name: "WISEA J042340.55-450133.6"
short_description: "Two dusty spiral galaxies merging, with their first exact distance from Euclid's infrared spectrum"
claim: "Candidate double-nucleus merger in Euclid DR1 at z = 0.20498 +/- 0.00008, from He I 1.083, Pa gamma, [Fe II] 1.257 and Pa beta in its public Euclid spectrum. No spectroscopic redshift was found in the sources checked, and none of the Euclid pipeline's five equal candidates (0.181 to 3.061) matches. Two hearts lie 1.7 arcsec (6.0 kpc projected) apart with tails on both sides, and WISE brightness implies roughly 4-6 x 10^11 solar luminosities in the infrared."
claim_type: "first line-based redshift of a catalogued galaxy (candidate merger)"
status: candidate
kind: interacting-galaxy-candidates
uat:
  - "Galaxy mergers"
  - "Interacting galaxies"
  - "Luminous infrared galaxies"
  - "Tidal tails"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/euclid-j042340-450133-double-nucleus-merger-redshift/colour.webp"
      label: "Euclid H, Y and VIS in colour (N up, E left)"
    - src: "findings/assets/euclid-j042340-450133-double-nucleus-merger-redshift/vis.webp"
      label: "Euclid VIS, faint light lifted"
    - src: "findings/assets/euclid-j042340-450133-double-nucleus-merger-redshift/h.webp"
      label: "Euclid H, faint light lifted"
    - src: "findings/assets/euclid-j042340-450133-double-nucleus-merger-redshift/ground.webp"
      label: "Dark Energy Camera r+i, from the ground"
  crosshair: false
  fov_arcsec: 20
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 65.918968
  dec_deg: -45.025975
  epoch_mjd: null
identifiers:
  - "WISEA J042340.55-450133.6"
  - "Euclid DR1 -659189679450259749"
  - "Gaia DR3 4837616283340141440"
summary_rows:
  - label: redshift
    value: "0.20498 ± 0.00008"
    dim: "four lines fitted together"
  - label: control
    value: "score 12.0, next best 9.35"
    dim: "same four-line search on 539 Euclid spectra"
  - label: hearts
    value: '1.7" apart (6.0 kpc)'
    dim: "projected; the spectrum does not separate them"
  - label: infrared luminosity
    value: "about 4-6 x 10^11 Lsun"
    dim: "rough, from WISE 12 and 22 micron brightness"
viewer_data:
  plot:
    mode: spectrum
    x_label: "Observed wavelength (micrometres)"
    y_label: "Flux density (10^-16 erg/s/cm2/A)"
    invert_y: false
    series:
      - label: "Euclid NISP spectrum"
        color: "#0072B2"
        style: line
        points: [[1.2704,0.4822],[1.2717,0.4703],[1.2731,0.4795],[1.2744,0.483],[1.2758,0.4847],[1.2771,0.4763],[1.2784,0.4351],[1.2798,0.4468],[1.2811,0.46],[1.2825,0.477],[1.2838,0.4722],[1.2851,0.4531],[1.2865,0.4284],[1.2878,0.4384],[1.2892,0.4527],[1.2905,0.4582],[1.2918,0.4541],[1.2932,0.4657],[1.2945,0.4482],[1.2959,0.4564],[1.2972,0.4336],[1.2985,0.4693],[1.2999,0.4555],[1.3012,0.4455],[1.3026,0.4825],[1.3039,0.4978],[1.3052,0.5645],[1.3066,0.5386],[1.3079,0.4899],[1.3093,0.4746],[1.3106,0.4505],[1.3119,0.4415],[1.3133,0.4186],[1.3146,0.4244],[1.316,0.4343],[1.3173,0.4661],[1.3186,0.5024],[1.32,0.5356],[1.3213,0.4615],[1.3227,0.4243],[1.324,0.4106],[1.3253,0.4247],[1.3267,0.4084],[1.328,0.406],[1.3294,0.3859],[1.3307,0.3899],[1.332,0.4013],[1.3334,0.4113],[1.3347,0.4103],[1.3361,0.4131],[1.3374,0.4111],[1.3387,0.4084],[1.3401,0.4219],[1.3414,0.416],[1.3428,0.3784],[1.3441,0.4082],[1.3454,0.4181],[1.3468,0.4408],[1.3481,0.4339],[1.3495,0.4165],[1.3508,0.4085],[1.3521,0.4025],[1.3535,0.4162],[1.3548,0.422],[1.3562,0.4014],[1.3575,0.387],[1.3588,0.4204],[1.3602,0.4392],[1.3615,0.4308],[1.3629,0.4359],[1.3642,0.4356],[1.3655,0.4294],[1.3669,0.4036],[1.3682,0.404],[1.3696,0.414],[1.3709,0.4243],[1.3722,0.4103],[1.3736,0.4276],[1.3749,0.4589],[1.3763,0.4167],[1.3776,0.4052],[1.3789,0.4015],[1.3803,0.4126],[1.3816,0.4185],[1.383,0.4286],[1.3843,0.4156],[1.3856,0.4206],[1.387,0.4178],[1.3883,0.4302],[1.3897,0.4084],[1.391,0.4073],[1.3923,0.4163],[1.3937,0.4378],[1.395,0.4221],[1.3964,0.3997],[1.3977,0.3889],[1.399,0.399],[1.4004,0.429],[1.4017,0.4253],[1.4031,0.4228],[1.4044,0.4068],[1.4057,0.4142],[1.4071,0.4137],[1.4084,0.4046],[1.4098,0.4043],[1.4111,0.4055],[1.4124,0.3921],[1.4138,0.4134],[1.4151,0.3941],[1.4165,0.3944],[1.4178,0.4075],[1.4191,0.4105],[1.4205,0.4379],[1.4218,0.4076],[1.4232,0.4062],[1.4245,0.394],[1.4258,0.4015],[1.4272,0.4024],[1.4285,0.3973],[1.4299,0.3921],[1.4312,0.415],[1.4325,0.4195],[1.4339,0.4116],[1.4352,0.4106],[1.4366,0.4014],[1.4379,0.4078],[1.4392,0.4005],[1.4406,0.4079],[1.4419,0.4032],[1.4433,0.3924],[1.4446,0.4038],[1.4459,0.4053],[1.4473,0.4084],[1.4486,0.4019],[1.45,0.398],[1.4513,0.3825],[1.4526,0.3925],[1.454,0.3966],[1.4553,0.3846],[1.4567,0.4069],[1.458,0.3856],[1.4593,0.4052],[1.4607,0.3871],[1.462,0.4075],[1.4634,0.4046],[1.4647,0.4101],[1.466,0.4055],[1.4674,0.3851],[1.4687,0.3921],[1.4701,0.4081],[1.4714,0.3946],[1.4727,0.3801],[1.4741,0.3988],[1.4754,0.3856],[1.4768,0.4104],[1.4781,0.3995],[1.4794,0.3798],[1.4808,0.4045],[1.4821,0.3916],[1.4835,0.4074],[1.4848,0.4095],[1.4861,0.3991],[1.4875,0.3915],[1.4888,0.3865],[1.4902,0.3631],[1.4915,0.3895],[1.4928,0.3942],[1.4942,0.3806],[1.4955,0.3843],[1.4969,0.3701],[1.4982,0.3931],[1.4995,0.3679],[1.5009,0.3989],[1.5022,0.3752],[1.5036,0.3925],[1.5049,0.391],[1.5062,0.3988],[1.5076,0.3737],[1.5089,0.3825],[1.5103,0.3975],[1.5116,0.3953],[1.5129,0.4248],[1.5143,0.4503],[1.5156,0.4247],[1.517,0.4051],[1.5183,0.3872],[1.5196,0.3911],[1.521,0.3993],[1.5223,0.3625],[1.5237,0.3779],[1.525,0.3692],[1.5263,0.369],[1.5277,0.3777],[1.529,0.3772],[1.5304,0.3818],[1.5317,0.3703],[1.533,0.3675],[1.5344,0.3668],[1.5357,0.3787],[1.5371,0.3774],[1.5384,0.3459],[1.5397,0.3909],[1.5411,0.3953],[1.5424,0.42],[1.5438,0.4577],[1.5451,0.5795],[1.5464,0.4293],[1.5478,0.3675],[1.5491,0.395],[1.5505,0.3734],[1.5518,0.3716],[1.5531,0.3779],[1.5545,0.3662],[1.5558,0.3613],[1.5572,0.361],[1.5585,0.3647],[1.5598,0.3672],[1.5612,0.3754],[1.5625,0.3737],[1.5639,0.3632],[1.5652,0.3479],[1.5665,0.3548],[1.5679,0.3797],[1.5692,0.3736],[1.5706,0.3646],[1.5719,0.358],[1.5732,0.3589],[1.5746,0.3912],[1.5759,0.3838],[1.5773,0.3644],[1.5786,0.3759],[1.5799,0.3693],[1.5813,0.3695],[1.5826,0.358],[1.584,0.3667],[1.5853,0.3689],[1.5866,0.3601],[1.588,0.3763],[1.5893,0.3713]]
      - label: "Fit: four lines at z = 0.20498"
        color: "#D55E00"
        style: line
        points: [[1.2704,0.4839],[1.2717,0.4812],[1.2731,0.4786],[1.2744,0.476],[1.2758,0.4735],[1.2771,0.4712],[1.2784,0.4689],[1.2798,0.4666],[1.2811,0.4644],[1.2825,0.4624],[1.2838,0.4603],[1.2851,0.4584],[1.2865,0.4565],[1.2878,0.4546],[1.2892,0.4529],[1.2905,0.4512],[1.2918,0.4495],[1.2932,0.4479],[1.2945,0.4464],[1.2959,0.4449],[1.2972,0.4435],[1.2985,0.4421],[1.2999,0.4409],[1.3012,0.4417],[1.3026,0.4584],[1.3039,0.5171],[1.3052,0.571],[1.3066,0.5316],[1.3079,0.4632],[1.3093,0.4367],[1.3106,0.4321],[1.3119,0.431],[1.3133,0.4303],[1.3146,0.4321],[1.316,0.4486],[1.3173,0.4893],[1.3186,0.5069],[1.32,0.4703],[1.3213,0.4358],[1.3227,0.4259],[1.324,0.4243],[1.3253,0.4237],[1.3267,0.4231],[1.328,0.4226],[1.3294,0.4221],[1.3307,0.4216],[1.332,0.4211],[1.3334,0.4207],[1.3347,0.4202],[1.3361,0.4198],[1.3374,0.4194],[1.3387,0.4191],[1.3401,0.4187],[1.3414,0.4184],[1.3428,0.4181],[1.3441,0.4178],[1.3454,0.4175],[1.3468,0.4172],[1.3481,0.417],[1.3495,0.4167],[1.3508,0.4165],[1.3521,0.4163],[1.3535,0.4161],[1.3548,0.4159],[1.3562,0.4157],[1.3575,0.4155],[1.3588,0.4153],[1.3602,0.4152],[1.3615,0.415],[1.3629,0.4149],[1.3642,0.4147],[1.3655,0.4146],[1.3669,0.4145],[1.3682,0.4143],[1.3696,0.4142],[1.3709,0.4141],[1.3722,0.4139],[1.3736,0.4138],[1.3749,0.4137],[1.3763,0.4136],[1.3776,0.4135],[1.3789,0.4134],[1.3803,0.4132],[1.3816,0.4131],[1.383,0.413],[1.3843,0.4129],[1.3856,0.4128],[1.387,0.4127],[1.3883,0.4125],[1.3897,0.4124],[1.391,0.4123],[1.3923,0.4122],[1.3937,0.412],[1.395,0.4119],[1.3964,0.4118],[1.3977,0.4116],[1.399,0.4115],[1.4004,0.4113],[1.4017,0.4112],[1.4031,0.411],[1.4044,0.4108],[1.4057,0.4107],[1.4071,0.4105],[1.4084,0.4103],[1.4098,0.4101],[1.4111,0.4099],[1.4124,0.4098],[1.4138,0.4095],[1.4151,0.4093],[1.4165,0.4091],[1.4178,0.4089],[1.4191,0.4087],[1.4205,0.4085],[1.4218,0.4082],[1.4232,0.408],[1.4245,0.4077],[1.4258,0.4075],[1.4272,0.4072],[1.4285,0.4069],[1.4299,0.4067],[1.4312,0.4064],[1.4325,0.4061],[1.4339,0.4058],[1.4352,0.4055],[1.4366,0.4052],[1.4379,0.4049],[1.4392,0.4046],[1.4406,0.4042],[1.4419,0.4039],[1.4433,0.4036],[1.4446,0.4032],[1.4459,0.4029],[1.4473,0.4025],[1.4486,0.4022],[1.45,0.4018],[1.4513,0.4014],[1.4526,0.4011],[1.454,0.4007],[1.4553,0.4003],[1.4567,0.3999],[1.458,0.3995],[1.4593,0.3991],[1.4607,0.3987],[1.462,0.3983],[1.4634,0.3979],[1.4647,0.3974],[1.466,0.397],[1.4674,0.3966],[1.4687,0.3962],[1.4701,0.3957],[1.4714,0.3953],[1.4727,0.3949],[1.4741,0.3944],[1.4754,0.394],[1.4768,0.3935],[1.4781,0.3931],[1.4794,0.3926],[1.4808,0.3922],[1.4821,0.3917],[1.4835,0.3912],[1.4848,0.3908],[1.4861,0.3903],[1.4875,0.3899],[1.4888,0.3894],[1.4902,0.3889],[1.4915,0.3885],[1.4928,0.388],[1.4942,0.3875],[1.4955,0.3871],[1.4969,0.3866],[1.4982,0.3861],[1.4995,0.3857],[1.5009,0.3852],[1.5022,0.3848],[1.5036,0.3843],[1.5049,0.3838],[1.5062,0.3834],[1.5076,0.3829],[1.5089,0.3825],[1.5103,0.3827],[1.5116,0.3888],[1.5129,0.4149],[1.5143,0.4477],[1.5156,0.4367],[1.517,0.4],[1.5183,0.3825],[1.5196,0.3792],[1.521,0.3786],[1.5223,0.3782],[1.5237,0.3778],[1.525,0.3774],[1.5263,0.377],[1.5277,0.3766],[1.529,0.3762],[1.5304,0.3758],[1.5317,0.3754],[1.533,0.3751],[1.5344,0.3747],[1.5357,0.3744],[1.5371,0.374],[1.5384,0.3737],[1.5397,0.3736],[1.5411,0.3777],[1.5424,0.4099],[1.5438,0.4964],[1.5451,0.5478],[1.5464,0.4773],[1.5478,0.3984],[1.5491,0.3741],[1.5505,0.3711],[1.5518,0.3707],[1.5531,0.3705],[1.5545,0.3702],[1.5558,0.37],[1.5572,0.3698],[1.5585,0.3696],[1.5598,0.3694],[1.5612,0.3692],[1.5625,0.369],[1.5639,0.3689],[1.5652,0.3687],[1.5665,0.3685],[1.5679,0.3684],[1.5692,0.3683],[1.5706,0.3682],[1.5719,0.3681],[1.5732,0.368],[1.5746,0.3679],[1.5759,0.3678],[1.5773,0.3678],[1.5786,0.3677],[1.5799,0.3677],[1.5813,0.3676],[1.5826,0.3676],[1.584,0.3676],[1.5853,0.3676],[1.5866,0.3676],[1.588,0.3677],[1.5893,0.3677]]
reproduce:
  command: "python3 findings/code/euclid-j042340-450133-double-nucleus-merger-redshift/analyze.py"
  files:
    - path: findings/code/euclid-j042340-450133-double-nucleus-merger-redshift/analyze.py
      label: "Refits the four lines and prints the quoted numbers (needs numpy)"
    - path: findings/code/euclid-j042340-450133-double-nucleus-merger-redshift/spectrum.csv
      label: "Combined Euclid spectrum of the galaxy"
    - path: findings/code/euclid-j042340-450133-double-nucleus-merger-redshift/exposures.csv
      label: "The four separate exposures"
    - path: findings/code/euclid-j042340-450133-double-nucleus-merger-redshift/control_scores.csv
      label: "Four-line scores of 539 Euclid spectra"
    - path: findings/code/euclid-j042340-450133-double-nucleus-merger-redshift/redshifts.csv
      label: "Earlier automatic redshifts beside this one"
    - path: findings/code/euclid-j042340-450133-double-nucleus-merger-redshift/tails.csv
      label: "Brightness of hearts, tails and fan over sky noise in eight filters"
  repo: null
  data_inputs: "Euclid DR1 MER mosaics, morphology catalogue and SIR combined spectra, tile 102024499 (ESA, IRSA); Legacy Surveys DR10; AllWISE"
credit:
  observed_by: "ESA Euclid; Dark Energy Camera; NASA WISE"
  measured_by: "Survey catalogues; Derek Gathright with Claude (line fit, tails, separation)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter strange-shapes hunt"
data:
  survey: "Euclid; DECam; WISE"
  release: "Euclid DR1; Legacy Surveys DR10; AllWISE"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "VizieR: all 188 tables whose sky area covers the spot answered; 46 list the galaxy, all general surveys"
    - "Galaxy Zoo DESI (J/MNRAS/526/4768): automatic votes 0.54 merger, 0.17 major disturbance"
    - "NED: plain galaxy, no redshift"
    - "Euclid DR1 spectroscopic and photometric redshift tables"
    - "JHMW ring list and ECLIPSE lens list, by position; Skydex, by identifier; web search by name"
    - "SIMBAD: could not be checked, both mirrors failed on 2026-12-24"
  result: "Catalogued many times, and an automatic classifier already leaned towards a merger. No line-based redshift, and no note of the double nucleus, was found in the sources that answered."
reported_to: "Star Hunter report 179 (starhunter.fun/result/179); no astronomical authority yet"
---

## Plain-language summary
Two spiral galaxies in the southern constellation Caelum are merging: their bright hearts sit side by side, and gravity has thrown out a tail of stars on each side. Their light left 2.6 billion years ago, and most of the new stars appear to be hidden behind dust.

## Introduction
Dusty mergers are where galaxies grow fastest. Studying one needs its exact distance, and this one only had rough or conflicting automatic values.

## Methods
We ranked 1,779 large galaxies on one randomly drawn Euclid DR1 tile and looked at 40 pictures without seeing their scores. For the strangest we fitted four infrared lines with one shared redshift and width to its public Euclid spectrum. As a control we ran the same four-line search on 539 usable spectra from the same tile. We measured the tails in eight filters from two telescopes against 400 blank-sky apertures.

## Results
All four lines agree on z = 0.20498.

| Line | Seen at (Å) | Height / noise |
| --- | --- | --- |
| He I 1.083 | 13054 | 8.4 |
| Pa gamma | 13184 | 6.1 |
| [Fe II] 1.257 | 15147 | 7.5 |
| Pa beta | 15450 | 16.2 |

Pa beta, He I and [Fe II] appear in all four exposures. Pa gamma appears in three; the fourth has a negative artefact there. No control spectrum fits the pattern as well. The tails and a faint northern fan stand 3.5 to 62 times above the sky noise in every filter.

Pa beta alone gives about 8 solar masses of new stars a year before any dust correction. The WISE brightness, with the relations of Cluver et al. (2017), gives roughly 40 to 60, so most star formation appears hidden.

## Discussion
A chance line-up is unlikely, because the tails leave on both sides and the hearts share one envelope. Still, the spectrum blends both hearts, so it does not prove that they have the same redshift. The infrared luminosity is rough: it uses two WISE bands without correcting for redshift, and a dust-hidden active nucleus is not ruled out (W1-W2 = 0.65). A slit or integral-field spectrum that separates the hearts would settle both points.
