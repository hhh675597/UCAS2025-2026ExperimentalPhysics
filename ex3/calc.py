import math
import numpy as np

print(np.sqrt(0.5 * 14.9/5.32e-3)) # 52.92213033976663
print(np.sqrt(0.5 * 24.9/5.32e-3)) # 68.41
print(np.sqrt(0.5 * 34.9/5.32e-3)) # 81.00

print((76.38 / 1+ 157.20 / 2 + 236.72 / 3) * 0.5 / 3) # 38.98
print((89.46 / 1+ 182.20 / 2 + 274.94 / 3) * 0.5 / 3) # 45.37
print((57.30 / 1+ 123.44 / 2 + 186.20 / 3) * 0.5 / 3) # 30.18


a_1 = [
37.845, 
41.890,
46.535,
51.032,
55.673,
60.012,
64.210,
68.732,
73.240,
77.690 
]

a_2 = [
    40.440, 
    40.952,
    41.670,
    42.213,
    42.765,
    43.289,
    43.736,
    44.190,
    44.645,
    45.121
]

b = []
c = []
for i in range(5):
    b.append(a_2[i + 5] - a_2[i])
    c.append(b[i] * 4)
    print(f"b[i]:{b[i]}, c[i]:{c[i]}\n")

print(np.average(b))
print(np.average(c))
print(np.average(c) * 1.7)

lines = []
rows = 10
for i in range(rows):
    bi = f"{b[i]:.3f}" if i < len(b) else ""
    ci = f"{c[i]:.3f}" if i < len(c) else ""
    line_no = i + 1  # 表格从 1 开始编号
    cells = f"{line_no} & {a_2[i]:.3f} & {bi} & {ci}"
    line = r"\hline" + "\n" + cells + r"\\" + "\n"
    lines.append(line)

lines.append(r"\hline" + "\n")
lines.append(f"平均值 &  & {np.average(b):.3f} & {np.average(c):.3f} \\ " + "\n")
lines.append(r"\hline" + "\n")

out_path = "part2_table_rows.tex"
with open(out_path, "w", encoding="utf-8") as f:
    f.writelines(lines)

# \hline
# 1   & 39.981 & 2.197 & 0.879  \\ 
# \hline
# 2   & 40.491 & 2.108 & 0.843  \\ 
# \hline
# 3   & 40.855 & 2.198 & 0.879  \\ 
# \hline
# 4   & 41.332 & 2.193 & 0.877  \\ 
# \hline
# 5   & 41.713 & 2.199 & 0.880  \\ 
# \hline
# 6   & 42.178 &       &        \\ 
# \hline
# 7   & 42.599 &       &        \\ 
# \hline
# 8   & 43.053 &       &        \\ 
# \hline
# 9   & 43.525 &       &        \\ 
# \hline
# 10  & 43.912 &       &        \\ 
# \hline
# 平均值 &        & 2.179 & 0.872  \\
# \hline