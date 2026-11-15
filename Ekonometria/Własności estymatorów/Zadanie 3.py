# Author: Dawid Krysa
# Repository: https://github.com/dawidkrysa/WSB-Merito

import numpy as np
from scipy import stats

# Zadanie 3 (Sales Performance)
#
# Sales Performance. In exercise 7, the data on y = annual sales ($1000s) for
# new customer accounts and x = number of years of experience for a sample of
# 10 salespersons provided the estimated regression equation y_hat = 80 + 4x.
# For these data x_bar = 7, sum((x_i - x_bar)^2) = 142, and s = 4.6098.
#
# a) Develop a 95% confidence interval for the mean annual sales for all
#    salespersons with nine years of experience.
# b) The company is considering hiring Tom Smart, a salesperson with nine
#    years of experience. Develop a 95% prediction interval of annual sales
#    for Tom Smart.

# Given data
b0 = 80          # intercept
b1 = 4           # slope
n = 10           # sample size
x_mean = 7        # mean of x (years of experience)
ssx = 142        # sum((x_i - x_mean)^2)
s = 4.6098       # standard error of the estimate
x_p = 9          # years of experience for part a) and b)
alpha = 0.05     # 95% confidence level

# Point estimate and critical value (common for a) and b))
y_hat_p = b0 + b1 * x_p
t_crit = float(stats.t.ppf(1 - alpha / 2, df=n - 2))

print("""---------------------------------------------------------------
a) Develop a 95% confidence interval for the mean annual sales for all
   salespersons with nine years of experience.
---------------------------------------------------------------""")
# Standard error of the estimated mean response at x_p
s_yhat = float(s * np.sqrt(1 / n + (x_p - x_mean) ** 2 / ssx))
margin_ci = t_crit * s_yhat
lower_ci = y_hat_p - margin_ci
upper_ci = y_hat_p + margin_ci

print(f"y_hat (x = {x_p}) = {y_hat_p:.2f} ($1000s)")
print(f"Standard error s_yhat = {s_yhat:.4f}")
print(f"For alpha = {alpha} and df = {n - 2}, t critical value = {t_crit:.3f}")
print(f"Margin of error = {margin_ci:.2f} ($1000s)")
print(f"95% confidence interval: {y_hat_p:.2f} +- {margin_ci:.2f} "
      f"= [{lower_ci:.2f}, {upper_ci:.2f}] ($1000s)")



print("""---------------------------------------------------------------
b) The company is considering hiring Tom Smart, a salesperson with nine
   years of experience. Develop a 95% prediction interval of annual
   sales for Tom Smart.
---------------------------------------------------------------""")
s_pred = float(s * np.sqrt(1 + 1 / n + (x_p - x_mean) ** 2 / ssx))
margin_pi = t_crit * s_pred
lower_pi = y_hat_p - margin_pi
upper_pi = y_hat_p + margin_pi

print(f"y_hat (x = {x_p}) = {y_hat_p:.2f} ($1000s)")
print(f"Standard error s_pred = {s_pred:.4f}")
print(f"For alpha = {alpha} and df = {n - 2}, t critical value = {t_crit:.3f}")
print(f"Margin of error = {margin_pi:.2f} ($1000s)")
print(f"95% prediction interval: {y_hat_p:.2f} +- {margin_pi:.2f} "
      f"= [{lower_pi:.2f}, {upper_pi:.2f}] ($1000s)")

# Comparison of both intervals
print(f"""
Width of the confidence interval (mean sales) = {upper_ci - lower_ci:.2f} ($1000s)
Width of the prediction interval (Tom Smart)  = {upper_pi - lower_pi:.2f} ($1000s)
""")