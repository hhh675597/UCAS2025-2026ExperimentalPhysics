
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
y1 = np.array([0.580, 0.517, 0.421, 0.267, 0.138, 0.030, 0.000])
x = (np.array([1.000, 0.933, 0.750, 0.500, 0.250, 0.067, 0.000]) * 0.580).reshape(-1, 1)

# Perform linear regression
model = LinearRegression()
model.fit(x, y1)
# Get the slope and intercept of the line best fit
slope = model.coef_[0]
intercept = model.intercept_
print(f"Slope: {slope}")
# Generate predictions
y_pred = model.predict(x)

# Plotting
plt.scatter(x, y1, color='blue', label='Data Points')
plt.plot(x, y_pred, color='red', label='Linear Regression Line')
plt.title('Linear Regression of $M_i$ vs $\\bar{l}_i$')
plt.xlabel(r'$I_{max} \cos^2 \theta$')
plt.ylabel('$I-I_{min}$')
plt.legend()
plt.grid()
plt.savefig("Figs/part2_I-cosine.pdf")
