# Author: Dawid Krysa
# Repository: https://github.com/dawidkrysa/WSB-Merito

import numpy as np

# Zadanie 5 (Air Quality Index)
#
# Air Quality Index. The Los Angeles Times regularly reports the air quality
# index for various areas of Southern California. A sample of air quality
# index values for Pomona provided the following data:
# 28, 42, 58, 48, 45, 55, 60, 49, and 50.
#
# a) Compute the range and interquartile range.
# b) Compute the sample variance and sample standard deviation.
# c) A sample of air quality index readings for Anaheim provided a sample
#    mean of 48.5, a sample variance of 136, and a sample standard deviation
#    of 11.66. What comparisons can you make between the air quality in
#    Pomona and that in Anaheim on the basis of these descriptive statistics?

x = np.array([
    28,
    42,
    58,
    48,
    45,
    55,
    60,
    49,
    50
])

print("""---------------------------------------------------------------
a) Compute the range and interquartile range.
---------------------------------------------------------------""")

print(f"Range = {x.max() - x.min()}")
print(f"IQR = {float(np.quantile(x,0.75) - np.quantile(x,0.25)):.0f}")

print("""---------------------------------------------------------------
b) Compute the sample variance and sample standard deviation.
---------------------------------------------------------------""")
n = len(x)
x_mean = x.mean()
s_2 = np.sum((x-x_mean)**2)/(n-1)
s = np.sqrt(s_2)

print(f"Variance = {float(s_2):.2f}")
print(f"Standard Deviation = {s:.2f}")

# Test using built-in functions (ddof=1 -> sample variance)
print(f"Variance (built in function) = {np.var(x, ddof=1):.2f}")
print(f"Standard Deviation (built in function) = {np.std(x,ddof=1):.2f}")

print("""---------------------------------------------------------------
c) A sample of air quality index readings for Anaheim provided a sample
   mean of 48.5, a sample variance of 136, and a sample standard deviation
   of 11.66. What comparisons can you make between the air quality in
   Pomona and that in Anaheim on the basis of these descriptive statistics?
---------------------------------------------------------------""")
anaheim_mean, anaheim_var, anaheim_std = 48.5, 136, 11.66

cv_pomona = s / x_mean * 100
cv_anaheim = anaheim_std / anaheim_mean * 100

print(f"Pomona:  mean = {x_mean:.2f}, variance = {float(s_2):.2f}, standard deviation = {s:.2f}")
print(f"Anaheim: mean = {anaheim_mean:.2f}, variance = {anaheim_var:.2f}, standard deviation = {anaheim_std:.2f}")

print(f"""
- The means are almost identical, so the average air quality in both cities is similar.
- Anaheim has a larger variance and standard deviation, so its air quality is more variable.
  This is confirmed by the coefficient of variation: {float(cv_pomona):.2f}% for Pomona
  and {cv_anaheim:.2f}% for Anaheim.
- Pomona is more stable and therefore more predictable in terms of air quality.
""")