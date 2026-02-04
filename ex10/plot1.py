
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
\hline 
        1.31 & 0.1 & 0.01 \\ 
        \hline 
        1.41 & 0.1 & 0.01 \\ 
        \hline 
        1.51 & 0.1 & 0.01 \\
        \hline 
        1.60 & 0.1 & 0.01 \\ 
        \hline 
        1.71 & 0.2 & 0.02 \\ 
        \hline 
        1.82 & 0.2 & 0.02 \\
        \hline
        1.91 & 0.3 & 0.03 \\
        \hline
        2.01 & 0.3 & 0.03 \\
        \hline
        2.11 & 0.4 & 0.04 \\
        \hline
        2.20 & 0.4 & 0.04 \\
        \hline
        2.31 & 0.5 & 0.05 \\
        \hline
        2.40 & 0.6 & 0.06 \\
        \hline
        2.50 & 0.7 & 0.07 \\
        \hline
        2.60 & 0.8 & 0.08 \\
        \hline
        2.71 & 0.9 & 0.09 \\
        \hline
        2.80 & 1.0 & 0.10 \\
        \hline
        2.91 & 1.1 & 0.11 \\
        \hline
        3.01 & 1.3 & 0.13 \\
        \hline
        3.12 & 1.4 & 0.14 \\
        \hline
        3.20 & 1.6 & 0.16 \\
        \hline
        3.30 & 1.8 & 0.18 \\
        \hline
        3.41 & 2.0 & 0.20 \\
        \hline
        3.51 & 2.3 & 0.23 \\
        \hline
        3.61 & 2.6 & 0.26 \\
        \hline
        3.71 & 2.9 & 0.29 \\
        \hline
        3.80 & 3.3 & 0.33 \\
        \hline
        3.91 & 3.8 & 0.38 \\
        \hline
        4.00 & 4.3 & 0.43 \\
        \hline
        4.11 & 4.9 & 0.49 \\
        \hline
        4.20 & 5.5 & 0.55 \\
        \hline
        4.30 & 6.6 & 0.66 \\
        \hline
        4.40 & 7.7 & 0.77 \\
        \hline
        4.50 & 8.9 & 0.89 \\
        \hline
        4.60 & 10.5 & 1.05 \\
        \hline
        4.71 & 12.9 & 1.29 \\
        \hline
        4.81 & 15.1 & 1.51 \\
        \hline
        4.90 & 18.0 & 1.80 \\
        \hline
        5.00 & 21.7 & 2.17 \\
        \hline
        5.09 & 25.6 & 2.56 \\
        \hline
        5.21 & 32.1 & 3.21 \\
        \hline
        5.30 & 38.6 & 3.86 \\
        \hline
        5.40 & 46.3 & 4.63 \\
        \hline
        5.49 & 55.7 & 5.57 \\
        \hline
        5.59 & 66.8 & 6.68 \\
        \hline
        5.70 & 82.5 & 8.25 \\
        \hline
        5.81 & 98.8 & 9.88 \\
        \hline
        5.90 & 115.6 & 11.56 \\
        \hline
        6.00 & 135.8 & 13.58 \\
        \hline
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

x_list = extract_number(data, pos=0)
y_list = extract_number(data, pos=-1)

x = np.array(x_list)
y = np.array(y_list)

def exponential_func(x, a, b):
    return a * np.exp(b * x)

popt, pcov = curve_fit(exponential_func, x, y, p0=[0.01, 1])
a, b = popt


print(f"拟合结果: y = {a:.4f} * exp({b:.4f} * x)")

# 绘图
x_fit = np.linspace(min(x), max(x), 100)
y_fit = exponential_func(x_fit, a, b)

plt.figure(figsize=(8, 6))
plt.scatter(x, y, label='data point', color='blue')
plt.plot(x_fit, y_fit, label=f'fit: y = {a:.4f}·exp({b:.4f}x)', color='red')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.title('$I(\mathrm{mA})-U(\mathrm{V})$ curve fitting')
plt.grid(True)
# plt.show()
plt.savefig('Figs/part1_IvsU.pdf')