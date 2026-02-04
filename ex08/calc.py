import numpy as np

# \[\frac{e}{m} = \frac{8 \pi^2 U_2 (D_0^2+L^2)}{(\mu_0NIh)^2}\]
# $I_{avg}$ & 1.475 & 1.585 & 1.69 & 1.76 \\
def calculate_e_over_m(U2, D0, L, mu0, N, I_avg, h):
    numerator = 8 * np.pi**2 * U2 * (D0**2 + L**2)
    denominator = (mu0 * N * I_avg * h)**2
    e_over_m = numerator / denominator
    return e_over_m

mu_0 = 4 * np.pi * 1e-7  # T·m/A (permeability of free space)
N = 535
L = 0.235
D_0 = 0.092
h = 0.135

U2 = [700, 800, 900, 1000]
I_avg = [1.475, 1.585, 1.69, 1.76]
results = []

for u2, i_avg in zip(U2, I_avg):
    e_m = calculate_e_over_m(u2, D_0, L, mu_0, N, i_avg, h)
    results.append(e_m)
    print(f"U2: {u2} V, I_avg: {i_avg} A => e/m: {e_m:.2e} C/kg")

print(np.average(np.array(results)))
# 195063530920 = 1.95e11