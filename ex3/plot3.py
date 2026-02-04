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
y = np.array([82.51, 75.70, 132.90, 68.00, 132.61])
x = np.array([5.32, 5.51, 2.04, 2.07, 2.08]).reshape(-1, 1)
x = np.log(x/1000)
y = np.log(y)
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
plt.title('Linear Regression of $\\log(f_1)$ vs $\\log \\mu$')
plt.ylabel('$\\log(f_1)$')
plt.xlabel('$\\log \\mu$')
plt.legend()
plt.grid()

# Add the equation of the line
plt.text(-6.35, 3.52, f"$\\log(f_1) = {slope:.2f}\\log \\mu + {intercept:.2f}$, $R^2 = {r_squared:.2f}$", fontsize=12)

plt.savefig("Figs/part1_logf-logmu.pdf")

