FIRST_WALL, SECOND_WALL = 4.879, 2.041  # measured Dec 20, 2026
floo_first = FIRST_WALL * (2 * 0.045 + 2 * 0.015) / 3600
floo_second = SECOND_WALL * (2 * 0.045 + 2 * 0.015) / 3600
e2b_install_10s = 10 * (2 * 0.000014 + 0.5 * 0.0000045)
e2b_install_20s = 20 * (2 * 0.000014 + 0.5 * 0.0000045)
print(f"floo_first=${floo_first:.6f} floo_second=${floo_second:.6f} e2b_install_10s=${e2b_install_10s:.6f} e2b_install_20s=${e2b_install_20s:.6f}")
