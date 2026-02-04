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

data_u = [
    -0.00193187, 0.0895101, 0.180308, 0.271106, 0.362226, 0.453025, 0.544467,
    0.635265, 0.726063, 0.816217, 0.907982, 0.997814, 1.08926, 1.17941,
    1.27117, 1.36165
]

data_i = [
    3.52e-06, 9.37e-05, 0.000183832, 0.000277205, 0.00036092, 0.000454294, 0.000541228,
    0.000634602, 0.000724756, 0.00081491, 0.000905064, 0.00100166, 0.00108859, 0.00118197,
    0.00126568, 0.00135583
]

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
plt.savefig("Figs/plot2.pdf")


