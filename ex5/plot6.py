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
y = np.array([0.0, 36.8, 54.9, 72.5, 90.7, 108.5, 127.0, 145.1])
x = np.array([0, 50, 75, 100, 125, 150, 175, 200]).reshape(-1, 1)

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
plt.text(0, 120, f"$B = {slope:.2f}I_M + {intercept:.2f}$, $R^2 = {r_squared:.2f}$", fontsize=12)

plt.savefig("Figs/part1_B-Im-ac.pdf")

