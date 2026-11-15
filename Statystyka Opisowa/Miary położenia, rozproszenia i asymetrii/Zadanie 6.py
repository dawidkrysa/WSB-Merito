# Author: Dawid Krysa
# Repository: https://github.com/dawidkrysa/WSB-Merito

import numpy as np
import matplotlib.pyplot as plt

# Zadanie 6 (Apple iPads in Schools)
#
# Apple iPads in Schools. The New York Times reported that Apple has unveiled
# a new iPad marketed specifically to school districts for use by students
# (The New York Times website). The 24.6-centimeter iPads will have faster
# processors and a cheaper price point in an effort to take market share away
# from Google Chromebooks in public school districts. Suppose that the
# following data represent the percentages of students currently using Apple
# iPads for a sample of 18 U.S. public school districts.
#
# 15 22 12 21 26 18 42 29 64 20 15 22 18 24 27 24 26 19
#
# a) Compute the mean and median percentage of students currently using
#    Apple iPads.
# b) Compare the first and third quartiles for these data.
# c) Compute the range and interquartile range for these data.
# d) Compute the variance and standard deviation for these data.
# e) Are there any outliers in these data?
# f) Based on your calculated values, what can we say about the percentage of
#    students using iPads in public school districts?

x = np.array([
    15, 22, 12, 21, 26, 18, 42, 29, 64,
    20, 15, 22, 18, 24, 27, 24, 26, 19
])

n = len(x)

print("""---------------------------------------------------------------
a) Compute the mean and median percentage of students currently
   using Apple iPads.
---------------------------------------------------------------""")
x_mean = float(np.mean(x))
x_median = float(np.median(x))

print(f"Mean = {x_mean:.2f} %")
print(f"Median = {x_median:.2f} %")


print("""---------------------------------------------------------------
b) Compare the first and third quartiles for these data.
---------------------------------------------------------------""")
Q1 = float(np.quantile(x,0.25))
Q3 = float(np.quantile(x,0.75))

print(f"""
Q1 = {Q1:.2f}% means that 25% of the districts have at most {Q1:.2f}% of students
using iPads, while Q3 = {Q3:.2f}% means that 75% of the districts have at most {Q3:.2f}%.
The middle 50% of districts are between {Q1:.2f}% and {Q3:.2f}%.
The median ({x_median:.2f}%) is {x_median - Q1:.2f} p.p. above Q1 and {Q3 - x_median:.2f} p.p. below Q3,
so the central part of the distribution is almost symmetric.
""")

print("""---------------------------------------------------------------
c) Compute the range and interquartile range for these data.
---------------------------------------------------------------""")
rng = float(x.max() - x.min())
IQR = Q3 - Q1

print(f"Range = {rng:.2f}%, Interquartile Range = {IQR:.2f}%")

print("""---------------------------------------------------------------
d) Compute the variance and standard deviation for these data.
---------------------------------------------------------------""")
s_2 = float(np.sum((x - x_mean) ** 2) / (n - 1))
s = float(np.sqrt(s_2))

print(f"Variance = {float(s_2):.2f}")
print(f"Standard Deviation = {s:.2f}")

# Test using built-in functions (ddof=1 -> sample variance)
print(f"Variance (built in function) = {float(np.var(x, ddof=1)):.2f}")
print(f"Standard Deviation (built in function) = {float(np.std(x, ddof=1)):.2f}%")


print("""---------------------------------------------------------------
e) Are there any outliers in these data?
---------------------------------------------------------------""")
# Method: z-score
z = (x - x_mean) / s
print(f"Outliers by z-score (|z| > 3): {x[np.abs(z) > 3]}")

print("""---------------------------------------------------------------
f) Based on your calculated values, what can we say about the percentage
   of students using iPads in public school districts?
---------------------------------------------------------------""")
plt.hist(x, bins=8, edgecolor="black")
plt.title("Percentage of students using iPads in 18 school districts")
plt.xlabel("Students using iPads [%]")
plt.ylabel("Number of districts")
plt.show()

print(f"""
- The mean ({x_mean:.2f}%) is larger than the median ({x_median:.2f}%) and the histogram has a long
  right tail, so the distribution is right-skewed: in most districts the share of
  students using iPads is low, while a few districts have a much higher share.
- The middle 50% of districts are between {Q1:.2f}% and {Q3:.2f}% (IQR = {IQR:.2f} p.p.),
  so a typical district has about one in five students using iPads.
- The value 64% is an outlier. These districts use iPads much more than the rest.
- The standard deviation ({s:.2f} p.p.) is inflated by these outlier, so the median
  and IQR describe a typical district better than the mean and standard deviation.
""")