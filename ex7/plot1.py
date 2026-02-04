
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import re
import scipy
from scipy.optimize import curve_fit

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "CMU Serif",
})
matplotlib.rcParams['mathtext.fontset'] = 'stix'
plt.style.use('seaborn-v0_8-paper')

data = """
25 & 35.09 & 34.94 & 34.86 & 34.44 & 35.52 & 34.97 & 0.0057 & 0.597 & 0.621 \\
30 & 24.06 & 23.86 & 24.02 & 23.95 & 24.17 & 24.01 & 0.0083 & 0.410 & 0.451 \\
35 & 17.95 & 17.36 & 18.10 & 17.60 & 17.85 & 17.77 & 0.0113 & 0.303 & 0.312 \\
40 & 12.83 & 12.26 & 12.88 & 12.93 & 12.61 & 12.70 & 0.0157 & 0.217 & 0.231 \\
45 & 10.03 & 10.10 & 10.11 & 10.08 & 10.05 & 10.07 & 0.0199 & 0.172 & 0.172 \\
50 & 7.62 & 7.68 & 7.84 & 7.70 & 7.49 & 7.67 & 0.0261 & 0.131 & 0.126 \\
55 & 6.21 & 6.13 & 5.99 & 6.15 & 6.01 & 6.10 & 0.0328 & 0.104 & 0.098 \\
"""

def extract_number(s, pos=0):
    y_list = []
    for line in s.strip().split('\n'):
        if '&' not in line:
            continue
        parts = line.split('&')
        cell = parts[pos]
        match = re.search(r'([-+]?\d*\.?\d+)', cell)
        if match:
            y_list.append(float(match.group(1)))
    return y_list

temp = extract_number(data, 0)
data_measure = extract_number(data, -2)
data_std = extract_number(data, -1)

relative_err = (np.abs(np.array(data_measure) - np.array(data_std)) / np.array(data_std)).tolist()
print("Relative errors:", relative_err)

from sklearn.linear_model import LinearRegression
y = np.array(data_measure)
x = np.array(temp).reshape(-1, 1)
model = LinearRegression()
model.fit(x, y)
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
plt.title('Linear Regression of $\eta$ vs $T$')
plt.ylabel('$\eta$')
plt.xlabel('$T \\mathrm{(^\\circ C)}$')
plt.legend()
plt.grid()

# Add the equation of the line
plt.text(35, 0.4, f"$\eta = {slope:.2f}T + {intercept:.2f}$, $R^2 = {r_squared:.2f}$", fontsize=12)

plt.savefig("Figs/part2.pdf")