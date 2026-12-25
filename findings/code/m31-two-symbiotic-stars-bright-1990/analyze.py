"""Prints every brightness number quoted in the entry, from the tables beside this file."""
import pathlib
import pandas as pd

H = pathlib.Path(__file__).parent
plates = pd.read_csv(H / "plate_brightness.csv")
digital = pd.read_csv(H / "digital_brightness.csv")
published = pd.read_csv(H / "published_brightness.csv")
sample = pd.read_csv(H / "symbiotic_stars_1990_and_2000.csv")

for star in ("M31SyS J004421.89+415125.6", "M31SyS J004353.59+415323.3"):
    b0 = published[(published.star == star) & (published["filter"] == "B") & (published.when == "Sep 1990")].mag.iloc[0]
    print(f"{star}: B {b0:.2f} in September 1990")
    p = plates[plates.star == star]
    for r in p.itertuples():
        text = f"seen, B {r.B_mag:.2f} +- {r.error:.2f}" if r.seen == "yes" else f"not seen, limit B {r.plate_limit:.2f}"
        print(f"  {r.date}  {text}  (chance {r.chance_empty_sky_is_as_bright})")
    g = digital[(digital.star == star) & (digital.LGGS_band == "B")].copy()
    g["when"] = g.year.round(1)
    for year, q in g.groupby("when"):
        a, b = q["mag_if_B_minus_V_0.2"].mean(), q["mag_if_B_minus_V_0.8"].mean()
        limit = q.limit_3sigma.mean()
        if a > limit:
            print(f"  {year:.1f}  not detected, fainter than about B {limit:.1f}")
            continue
        left = [100 * 10 ** (-0.4 * (m - b0)) for m in (b, a)]
        print(f"  {year:.1f}  B {a:.2f} to {b:.2f}, {left[0]:.1f} to {left[1]:.1f}% of the 1990 light")

c = plates[plates.star.str.startswith("compare")]
c = c.assign(late=c.year > 1990)
print("comparison stars, median plate magnitude before and after 1990:")
print(c.pivot_table(index="star", columns="late", values="B_mag", aggfunc="median").round(2).to_string())
s = sample[sample.covered_in_1990 == "yes"]
bright = s[(s.B90 < 21) & (s.B90.notna())]
print(f"known symbiotic stars covered in 1990: {len(s)} of {len(sample)}; brighter than B 21 then: {len(bright)}")
print(bright[["star", "B90", "V90", "B00", "V00"]].to_string(index=False))
