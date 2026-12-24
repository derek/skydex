"""Two small models shared by figure.py: an orbit's speed curve and the light lost when a small star slides behind a bigger one."""
import numpy as np
def speed(t, P, e, T, w, K, g):
    M = (2 * np.pi * (np.asarray(t) - T) / P + np.pi) % (2 * np.pi) - np.pi; E = M + e * np.sign(np.sin(M)) * .85
    for _ in range(25): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2)); return g + K * (np.cos(nu + w) + e * np.cos(w))
def dip_shape(t, r, A=.95, B=.48, v=8.606):      # share of the small star hidden; radii in Suns, speed in Suns per day
    z = np.hypot(r["miss_distance_suns"][1], v * (np.asarray(t) - r["middle_btjd"][1])); o = np.where(z <= A - B, 1., 0.); k = (z > A - B) & (z < A + B); y = z[k]
    a1 = np.arccos((y**2 + B**2 - A**2) / (2 * y * B)); a2 = np.arccos((y**2 + A**2 - B**2) / (2 * y * A)); o[k] = (B**2 * a1 + A**2 * a2 - .5 * np.sqrt((A + B - y) * (y + B - A) * (y - B + A) * (y + B + A))) / (np.pi * B**2); return o
