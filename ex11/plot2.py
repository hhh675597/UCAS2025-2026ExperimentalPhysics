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
1.88 & 2 & -77.84  & 0.326 & 1.630  \\ 
\hline
2.00 & 2 & -70.85  & 0.506 & 2.530  \\ 
\hline
2.08 & 2 & -61.50  & 0.725 & 3.625  \\ 
\hline
2.15 & 2 & -44.25  & 1.06 & 5.03  \\ 
\hline
2.19 & 2 & -30.55  & 1.28 & 6.40  \\ 
\hline
2.22 & 2 & -16.16  & 1.45 & 7.25  \\ 
\hline
2.24 & 2 & -3.94   & 1.45 & 7.25  \\ 
\hline
2.25 & 2 & 2.13    & 1.46 & 7.30  \\ 
\hline
2.26 & 2 & 5.67    & 1.45 & 7.25  \\ 
\hline
2.28 & 2 & 14.16   & 1.42 & 7.10  \\ 
\hline
2.30 & 2 & 26.85   & 1.30 & 6.50  \\ 
\hline
2.36 & 2 & 46.67   & 0.988 & 4.940  \\ 
\hline
2.43 & 2 & 60.02   & 0.704 & 3.520  \\ 
\hline
2.62 & 2 & 70.87   & 0.362 & 1.610  \\ 
\hline
3.18 & 2 & 76.33   & 0.157 & 0.785  \\
\hline
"""

def extract_last_numbers(s):
    """从LaTeX表格字符串中提取每行的最后一个数字"""
    y_list = []
    for line in s.strip().split('\n'):
        # 跳过 \hline 行
        if '&' not in line:
            continue
        # 按 & 分割,取第三个单元格
        parts = line.split('&')
        cell = parts[2]
        # 提取数字(去除 \\ 和空格)
        import re
        match = re.search(r'([-+]?\d*\.?\d+)', cell)
        if match:
            y_list.append(float(match.group(1)))
    return y_list

y_list = extract_last_numbers(string)

x_list = [
    1.88, 2.00, 2.08, 2.15, 2.19,
    2.22, 2.24, 2.25, 2.26, 2.28,
    2.30, 2.36, 2.43, 2.62, 3.18
]

# Data
y = np.array(y_list)
x = np.array(x_list).reshape(-1, 1)

# Define arccos function
def arctan_func(x, a, b, c, d):
    return a * np.arctan(b * (x - c)) + d

# Fit the data using curve_fit
popt, pcov = curve_fit(arctan_func, x.flatten(), y)

# Plot the original data
plt.scatter(x, y, label='Data', color='blue', alpha=0.7)

# Plot the fitted curve
x_fit = np.linspace(min(x), max(x), 100)
y_fit = arctan_func(x_fit, *popt)
plt.plot(x_fit, y_fit, label='Arctan Fit', color='purple', alpha=0.7)

# Add labels and legend
plt.ylabel('$\Delta \phi/^\circ$')
plt.xlabel('$f/\mathrm{kHz}$')
plt.legend()
plt.title('$\Delta \phi \sim f$ Curve')
plt.grid(True)

# Show plot
plt.savefig('Figs/plot2.pdf')