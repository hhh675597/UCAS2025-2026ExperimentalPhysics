import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import matplotlib
from scipy.optimize import curve_fit

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "CMU Serif",
})
matplotlib.rcParams['mathtext.fontset'] = 'stix'
plt.style.use('seaborn-v0_8-paper')
string = """
\hline
2.050 & 2.00 & -116 & 85.61  & 1.51 & 999  & 0.0999 \\
2.150 & 2.00 & -102 & 78.95  & 1.72 & 527  & 0.0527 \\
2.200 & 2.00 & -84  & 66.53  & 1.75 & 262  & 0.0262 \\
2.231 & 2.00 & -38  & 30.52  & 1.77 & 126  & 0.0126 \\
2.240 & 2.00 & -8   & 6.45   & 1.78 & 102  & 0.0102 \\
2.247 & 2.00 & 0    & 0.00   & 1.78 & 94.9 & 0.0095 \\
2.250 & 2.00 & 10   & -8.10  & 1.77 & 95.4 & 0.0095 \\
2.253 & 2.00 & 32   & -25.95 & 1.77 & 97.6 & 0.0098 \\
2.256 & 2.00 & 42   & -34.11 & 1.78 & 99.9 & 0.0100 \\
2.265 & 2.00 & 56   & -45.66 & 1.79 & 124  & 0.0124 \\
2.275 & 2.00 & 72   & -58.97 & 1.79 & 157  & 0.0157 \\
2.320 & 2.00 & 94   & -78.51 & 1.75 & 363  & 0.0363 \\
2.400 & 2.00 & 94   & -81.22 & 1.62 & 769  & 0.0769 \\
2.600 & 2.00 & 94   & -87.98 & 1.25 & 1330 & 0.1330 \\
\hline
"""

def extract_last_numbers(s, pos=-1):
    """从LaTeX表格字符串中提取每行的最后一个数字"""
    y_list = []
    for line in s.strip().split('\n'):
        # 跳过 \hline 行
        if '&' not in line:
            continue
        # 按 & 分割,取第三个单元格
        parts = line.split('&')
        cell = parts[pos]
        # 提取数字(去除 \\ 和空格)
        import re
        match = re.search(r'([-+]?\d*\.?\d+)', cell)
        if match:
            y_list.append(float(match.group(1)))
    return y_list

y_list = extract_last_numbers(string, pos=-1)
x_list = extract_last_numbers(string, pos=0)

# Data
y = np.array(y_list)
x = np.array(x_list).reshape(-1, 1)

# Define arccos function
def poly(x, a, b, c, d, e):
    return a * x ** 3 + b * x ** 2 + c * x + d

# Fit the data using curve_fit
popt, pcov = curve_fit(poly, x.flatten(), y, maxfev=10000)

# Plot the original data
plt.scatter(x, y, label='Data', color='blue', alpha=0.7)

# Plot the fitted curve
x_fit = np.linspace(min(x), max(x), 100)
y_fit = poly(x_fit, *popt)
plt.plot(x_fit, y_fit, label='Polynomial Fit', color='purple', alpha=0.7)

# Add labels and legend
plt.ylabel('$I_{\mathrm{max}}/\mathrm{mA}$')
plt.xlabel('$f/\mathrm{kHz}$')
plt.legend()
plt.title('$I \sim f$ Curve')
plt.grid(True)


# Show plot
plt.savefig('Figs/plot4.pdf')