import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

def create_fourier_features(x, n_harmonics):
    """Create Fourier features up to n_harmonics."""
    # Convert to radians and normalize to [0, 2π]
    x_rad = (x * 2 * np.pi / 360).reshape(-1, 1)
    
    features = [np.ones(len(x))]  # Constant term
    for i in range(1, n_harmonics + 1):
        features.append(np.sin(i * x_rad[:, 0]))
        features.append(np.cos(i * x_rad[:, 0]))
    
    return np.column_stack(features)

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "CMU Serif",
})
# Data
x = np.array([0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 
              190, 200, 210, 220, 230, 240, 250, 260, 270, 280, 290, 300, 310, 320, 330, 340, 350, 360]).reshape(-1, 1)
y = np.array([8.39, 8.26, 7.79, 7.27, 6.42, 5.47, 4.23, 3.04, 1.76, 0.08, 1.26, 2.86, 4.12, 5.44, 
              6.37, 7.28, 7.90, 8.28, 8.39, 8.24, 7.79, 7.13, 6.14, 5.05, 3.90, 2.43, 1.44, 0.25, 
              1.64, 2.97, 4.41, 5.60, 6.59, 7.35, 7.93, 8.24, 8.39])

y2 = []
for angle in x:
    rad = angle[0] * np.pi / 180
    val = 8.39 * np.cos(rad)
    y2.append(abs(val))

import json
with open("part2_theoretical-U.json", "w", encoding="utf-8") as f:
    json.dump({"theoretical": y2}, f, ensure_ascii=False, indent=2)
y2 = np.array(y2)

# Create Fourier features
n_harmonics = 8  # Number of harmonics to use
X_fourier = create_fourier_features(x, n_harmonics)

# Fit models
model = LinearRegression()
model1 = LinearRegression()
model.fit(X_fourier, y)
model1.fit(X_fourier, y2)

# Generate smooth predictions
x_smooth = np.linspace(0, 360, 200)
X_fourier_smooth = create_fourier_features(x_smooth, n_harmonics)
y_pred = model.predict(X_fourier_smooth)
y2_pred = model1.predict(X_fourier_smooth)

# Create plot
plt.figure(figsize=(12, 8))

# Plot original data points
plt.scatter(x, y, color='blue', label='Data $U$', alpha=0.5)
plt.scatter(x, y2, color='red', label='Theoretical $U$', alpha=0.5)

# Plot regression lines
plt.plot(x_smooth, y_pred, color='blue', linestyle='-', label='Fourier Fit Data $U$')
plt.plot(x_smooth, y2_pred, color='red', linestyle='-', label='Fourier Fit Theoretical $U$')

# Add Pred std
plt.fill_between(x_smooth, y_pred - 0.1, y_pred + 0.1, color='pink', alpha=0.5, label='Pred Std')

# Customize plot
plt.xlabel('$\\theta(\mathrm{degree})$')
plt.ylabel('$U(\mathrm{mV})$')
plt.title('Fourier Series Regression of $U$ vs $\\theta$')
plt.grid(True, alpha=0.3)
plt.legend()


plt.savefig("Figs/part2_U-theta.pdf")

# Print model scores
print(f"R² score for y: {model.score(X_fourier, y):.4f}")
print(f"R² score for y2: {model1.score(X_fourier, y2):.4f}")

# Print Fourier coefficients
print("\nFourier coefficients for y:")
terms = ['Constant'] + [f'sin({i}x)' for i in range(1, n_harmonics + 1)] + [f'cos({i}x)' for i in range(1, n_harmonics + 1)]
for term, coef in zip(terms, model.coef_):
    print(f"{term}: {coef:.4f}")