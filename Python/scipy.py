import numpy as np
from scipy import integrate, linalg, optimize, stats

# 1. Integration: Calculate the definite integral of x^2 from 0 to 2
area, error = integrate.quad(lambda x: x**2, 0, 2)
print(f"Integral result: {area:.4f}")

# 2. Linear Algebra: Solve the system 3x + 2y = 5 and x + 2y = 5
A = np.array([[3, 2], [1, 2]])
B = np.array([5, 5])
solution = linalg.solve(A, B)
print(f"Linear equation solution (x, y): {solution}")

# 3. Optimization: Find the minimum value of f(x) = x^2 + 4
result = optimize.minimize(lambda x: x**2 + 4, x0=5)
print(f"Minimum occurs at x = {result.x[0]:.4f}")

# 4. Statistics: Run a one-sample t-test against a population mean of 25
sample_data = [22, 25, 19, 24, 28, 30]
t_stat, p_val = stats.ttest_1samp(sample_data, 25)
print(f"T-statistic: {t_stat:.4f}, P-value: {p_val:.4f}")
