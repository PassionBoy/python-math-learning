# -*- coding: utf-8 -*-
"""
Day 1：跑通第一行代码 + 画出 y = x² 的图像
对应的高数任务：理解函数、定义域与值域
"""

# ---------- 第 1 步：最经典的开头 ----------
print("Hello, Python!")
print("第一天，我开始学 Python 和高数了。")

# ---------- 第 2 步：感受一下"函数" ----------
# 高数里的函数 y = f(x)，在 Python 里就是一个 def 定义的函数
def f(x):
    return x ** 2          # ** 表示乘方，x ** 2 就是 x²

# 定义域：我们给 x 取几个值
xs = [-3, -2, -1, 0, 1, 2, 3]
# 值域：把每个 x 代进函数，得到对应的 y
ys = [f(x) for x in xs]

print("x 取值：", xs)
print("对应的 y = x²：", ys)
# 观察：不管 x 是正还是负，y 都 >= 0 —— 这就是这个函数的值域

# ---------- 第 3 步：画图（把高数变得看得见）----------
import numpy as np
import matplotlib.pyplot as plt

# 配置中文字体，让图上的中文能正常显示
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 用 numpy 生成连续的 x（-3 到 3 之间取 400 个点）
x = np.linspace(-3, 3, 400)
y = f(x)                       # 原函数 y = x²
dy = 2 * x                     # 导数 f'(x) = 2x（第 2 周会正式学）

plt.plot(x, y, label="f(x) = x²", linewidth=2)
plt.plot(x, dy, label="f'(x) = 2x", linestyle="--")
plt.axhline(0, color="gray", linewidth=0.5)   # 画 x 轴
plt.axvline(0, color="gray", linewidth=0.5)   # 画 y 轴
plt.xlabel("x")
plt.ylabel("y")
plt.title("Day 1: 函数 y=x² 和它的导数")
plt.legend()
plt.grid(alpha=0.3)
plt.show()                     # 弹出图像窗口

# ---------- 第 4 步：用 SymPy 验证导数 ----------
import sympy as sp
sx = sp.Symbol("x")
print("SymPy 算出 x² 的导数 =", sp.diff(sx ** 2, sx))
