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
y = np.array([0.0, 36.7, 72.8, 108.6, 144.5, 180.5, 217.0])
x = np.array([0, 50, 100, 150, 200, 250, 300]).reshape(-1, 1)

# Perform linear regression
model = LinearRegression()
model.fit(x, y)
# Get the slope and intercept of the line best fit
slope = model.coef_[0]
intercept = model.intercept_
print(f"Slope: {slope}")

# Get the R^2 value
r_squared = model.score(x, y)

# Generate predictions
y_pred = model.predict(x)

# Plotting
plt.scatter(x, y, color='blue', label='Data Points')
plt.plot(x, y_pred, color='red', label='Linear Regression Line')
plt.title('Linear Regression of $B$ vs $I_M$')
plt.xlabel('$I_M(\mathrm{mA})$')
plt.ylabel('$B(\mathrm{mT})$')
plt.legend()
plt.grid()

# Add the equation of the line
plt.text(0, 165, f"$B = {slope:.2f}I_M + {intercept:.2f}$, $R^2 = {r_squared:.2f}$", fontsize=12)

plt.savefig("Figs/part1_B-Im.pdf")

