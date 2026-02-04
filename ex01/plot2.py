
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
x = np.array([3.248, 3.495, 3.750, 3.925, 4.176, 4.349, 4.520, 4.718]).reshape(-1, 1)
y = np.array([26.2, 58.5, 91.3, 128.1, 157.4, 195.0, 238, 264])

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
plt.title('Linear Regression of $\\Delta Z_i$ vs $U_i$ ')
plt.xlabel('$\\Delta Z_i(\mathrm{mm})$')
plt.ylabel('$U_i(\mathrm{mV})$')
plt.legend()
plt.grid()
plt.savefig("Figs/part2_dZ-U.pdf")
