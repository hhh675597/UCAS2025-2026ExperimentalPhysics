import matplotlib.pyplot as plt
import matplotlib
import numpy as np
from scipy.interpolate import make_interp_spline

plt.rcParams.update({
    "text.usetex": False,
    "font.family": "CMU Serif",
})
matplotlib.rcParams['mathtext.fontset'] = 'stix'
plt.style.use('seaborn-v0_8-paper')

N1 = 150
R1 = 2
l = 0.13
R2 = 50000
C = 10e-6
N2 = 150
S = 1.24e-4


H = [3.60, 4.00, 9.12, 18.4, 22.0, 24.4, 26.0, 27.2, 29.6, 31.6, 33.6, 38.8, 42.0, 47.2, 58.0, 60.2, 65.4, 76.8, 80.6, 88.8]
B = [1.00, 1.20, 2.46, 4.80, 5.60, 6.40, 6.60, 7.00, 7.60, 8.00, 8.60, 9.80, 10.4, 11.8, 14.0, 15.4, 16.0, 16.9, 17.1, 17.2]

H = [N1 / (R1 * l) * i / 1000 for i in H]
B = [R2 * C / (N2 * S) * i for i in B]

mu_0 = 1 * np.pi * 1e-7
MU = [B[i] / H[i] / mu_0 / 10000 for i in range(len(H))]

print(H)
print(MU)

# Fit a polynomial regression model
degree = 6
coefficients = np.polyfit(H, MU, degree)
polynomial = np.poly1d(coefficients)

# Generate x values for the polynomial line
H_poly = np.linspace(min(H), max(H), 500)
MU_poly = polynomial(H_poly)

# Plot the original data points
plt.scatter(H, MU, color='blue', label='Data points')

# Plot the polynomial regression line
plt.plot(H_poly, MU_poly, color='red', label=f'Polynomial fit (degree {degree})')

# Add legend
plt.legend()

# Add labels and title
plt.xlabel('$H$ (A/m)')
plt.ylabel('$\mu$')
plt.title('$\mu$ vs $H$ of Ferrite')

# print the polynomial equation
print(polynomial)

# Add a grid for better readability
plt.grid(True)

# Show Plot
plt.savefig('part1_mu_vs_H.pdf')
