import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import matplotlib

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "CMU Serif",
})
matplotlib.rcParams['mathtext.fontset'] = 'stix'
plt.style.use('seaborn-v0_8-paper')

data_u = [-0.001, 0.248, 0.497, 0.746, 0.995, 1.244, 1.493, 1.742, 1.991, 2.240, 2.489, 2.738, 2.987, 3.236, 3.485, 3.734]
data_i = [0.0000, 0.0050, 0.0099, 0.0149, 0.0199, 0.0249, 0.0299, 0.0348, 0.0398, 0.0448, 0.0498, 0.0548, 0.0597, 0.0647, 0.0697, 0.0747]

# Data
y = np.array(data_u)
x = np.array(data_i).reshape(-1, 1)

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
plt.scatter(x, y, color='blue', alpha=0.7,  label='Data Points')
plt.plot(x, y_pred, color='purple', alpha = 0.7, label='Linear Regression Line')
plt.title('Linear Regression (Least Squares Method) of $U$ vs $I$')
plt.ylabel('$U (\\mathrm{V})$')
plt.xlabel('$I (\\mathrm{A})$')
plt.legend()
plt.grid()

# Add the equation of the line
plt.text(0.001, 7, f"$U = {slope:.2f}I + {intercept:.2f}$, $R^2 = {r_squared:.2f}$", fontsize=12)
print(f"Slope: {slope}, Intercept: {intercept}, R^2: {r_squared}")
plt.savefig("Figs/plot1.pdf")


