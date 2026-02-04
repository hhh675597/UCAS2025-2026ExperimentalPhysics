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
1.5  & 0.064 & 29.9 & 0.482 & 63.0 & 1.231 \\
3.0  & 0.064 & 30.9 & 0.342 & 64.8 & 0.850 \\
4.5  & 0.064 & 31.8 & 0.218 & 66.0 & 0.407 \\
6.0  & 0.063 & 32.8 & 0.153 & 67.5 & 0.360 \\
7.5  & 0.063 & 34.3 & 0.307 & 69.0 & 0.690 \\
9.0  & 0.062 & 35.9 & 0.580 & 70.6 & 1.040 \\
10.5 & 0.086 & 37.5 & 0.825 & 72.3 & 1.415 \\
12.0 & 0.132 & 39.0 & 0.892 & 74.1 & 1.532 \\
13.5 & 0.175 & 40.6 & 0.691 & 75.9 & 1.283 \\
15.0 & 0.232 & 42.0 & 0.360 & 78.1 & 0.693 \\
16.5 & 0.287 & 43.3 & 0.127 & 79.3 & 0.595 \\
18.0 & 0.319 & 45.0 & 0.282 & 79.6 & 0.614 \\
18.5 & 0.314 & 46.5 & 0.601 & 80.8 & 0.774 \\
19.2 & 0.312 & 48.0 & 0.931 & 82.1 & 1.051 \\
20.5 & 0.269 & 49.6 & 1.136 & 83.7 & 1.434 \\
21.9 & 0.209 & 51.1 & 1.050 & 85.2 & 1.678 \\
22.3 & 0.206 & 52.6 & 0.686 & 86.9 & 1.748 \\
22.5 & 0.211 & 54.0 & 0.290 & 89.2 & 1.397 \\
22.7 & 0.218 & 55.1 & 0.185 & 90.7 & 1.065 \\
24.0 & 0.330 & 55.5 & 0.215 & 92.3 & 0.989 \\
25.2 & 0.447 & 57.0 & 0.470 & 93.5 & 1.132 \\
26.8 & 0.592 & 58.5 & 0.831 & 95.1 & 1.440 \\
28.0 & 0.621 & 60.0 & 1.191 & 97.0 & 1.830 \\
28.2 & 0.613 & 61.5 & 1.347 & 98.0 & 1.965 \\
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

I1 = extract_number(data, 1)
I2 = extract_number(data, 3)
I3 = extract_number(data, 5)
I = I1 + I2 + I3
V1 = extract_number(data, 0)
V2 = extract_number(data, 2)
V3 = extract_number(data, 4)
V = V1 + V2 + V3

I = np.array(I)
V = (np.array(V)).reshape(-1, 1)

plt.plot(V, I, 'o-', label='data points')
plt.ylabel('$I_p$')
plt.xlabel('$V_{{G2k}}$')
plt.legend()
plt.grid()
# plt.show()
plt.savefig('Figs/part2.pdf', dpi=300)