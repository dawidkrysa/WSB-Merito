# Author: Dawid Krysa
# Repository: https://github.com/dawidkrysa/WSB-Merito

import numpy as np

# Theater Revenue. The owner of Showtime Movie Theaters, Inc., would like to
# predict weekly gross revenue as a function of advertising expenditures.
# Historical data for a sample of eight weeks follow.
#
# a. Develop an estimated regression equation with the amount of television
#    advertising as the independent variable.
# b. Develop an estimated regression equation with both television
#    advertising and newspaper advertising as the independent variables.
# c. Is the estimated regression equation coefficient for television
#    advertising expenditures the same in part (a) and in part (b)?
#    Interpret the coefficient in each case.
# d. Predict weekly gross revenue for a week when $3500 is spent on
#    television advertising and $2300 is spent on newspaper advertising.

# Weekly gross revenue in thousands of dollars
revenue_k = np.array(
    [
        96,
        90,
        95,
        92,
        95,
        94,
        94,
        94,
    ]
)

# Television advertising expenditures in thousands of dollars
tv_k = np.array(
    [
        5.0,
        2.0,
        4.0,
        2.5,
        3.0,
        3.5,
        2.5,
        3.0,
    ]
)

# Newspaper advertising expenditures in thousands of dollars
newspaper_k = np.array(
    [
        1.5,
        2.0,
        1.5,
        2.5,
        3.3,
        2.3,
        4.2,
        2.5,
    ]
)

# Values for the prediction in part d (in thousands of dollars)
tv_new = 3.5
newspaper_new = 2.3


print("""---------------------------------------------------------------
a. Develop an estimated regression equation with the amount of
   television advertising as the independent variable.
---------------------------------------------------------------""")
# Design matrix: column of ones (intercept) + TV advertising
X_a = np.column_stack([np.ones(len(tv_k)), tv_k])
# Least squares solution: [b0, b1]
b0_a, b1_a = np.linalg.lstsq(X_a, revenue_k, rcond=None)[0]
print(f"""Estimated regression equation:
    y = {b0_a:.4f} + {b1_a:.4f} * TV""")


print("""
---------------------------------------------------------------
b. Develop an estimated regression equation with both television
   advertising and newspaper advertising as the independent
   variables.
---------------------------------------------------------------""")
# Design matrix: intercept + TV advertising + newspaper advertising
X_b = np.column_stack([np.ones(len(tv_k)), tv_k, newspaper_k])
# Least squares solution: [b0, b1, b2]
b0_b, b1_b, b2_b = np.linalg.lstsq(X_b, revenue_k, rcond=None)[0]
print(f"""Estimated regression equation:
    y = {b0_b:.4f} + {b1_b:.4f} * TV + {b2_b:.4f} * Newspaper""")


print("""
---------------------------------------------------------------
c. Is the estimated regression equation coefficient for
   television advertising expenditures the same in part (a) and
   in part (b)? Interpret the coefficient in each case.
---------------------------------------------------------------""")
print(f"""TV coefficient in (a): {b1_a:.4f}
TV coefficient in (b): {b1_b:.4f}
The coefficients are different.

(a) Each additional $1000 on TV advertising increases weekly
    revenue by about ${b1_a * 1000:,.0f}.
(b) Each additional $1000 on TV advertising increases weekly
    revenue by about ${b1_b * 1000:,.0f}, holding newspaper
    advertising constant.""")


print("""
---------------------------------------------------------------
d. Predict weekly gross revenue for a week when $3500 is spent on
   television advertising and $2300 is spent on newspaper
   advertising.
---------------------------------------------------------------""")
# Use the equation from part (b)
revenue_pred = b0_b + b1_b * tv_new + b2_b * newspaper_new
print(f"""Predicted weekly gross revenue:
    {revenue_pred:.4f} thousand $ (about ${revenue_pred * 1000:,.0f})""")
