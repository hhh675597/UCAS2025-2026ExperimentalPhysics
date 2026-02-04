
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import matplotlib

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "CMU Serif",
})
matplotlib.rcParams['mathtext.fontset'] = 'stix'
# Data
x = np.array([250, 500, 750, 1000, 1250, 1500, 1750, 2000]).reshape(-1, 1)
y1 = np.array([0.23, 0.37, 0.51, 0.65, 0.82, 0.94, 1.05, 1.18])
y2 = np.array([0.24, 0.41, 0.54, 0.68, 0.82, 0.97, 1.07, 1.18])
y = np.average([y1, y2], axis=0)

# Perform linear regression
model = LinearRegression()
model.fit(x, y)
# Get the slope and intercept of the line best fit
slope = model.coef_[0]
intercept = model.intercept_
print(f"Slope: {slope}")
# Generate predictions
y_pred = model.predict(x)

# Plotting
plt.scatter(x, y, color='blue', label='Data Points')
plt.plot(x, y_pred, color='red', label='Linear Regression Line')
plt.title('Linear Regression of $M_i$ vs $\\bar{l}_i$')
plt.xlabel('$M_i(\mathrm{g})$')
plt.ylabel('$\\bar{l}_i(\mathrm{mm})$')
plt.legend()
plt.grid()
plt.savefig("Figs/part1_l-M.pdf")
