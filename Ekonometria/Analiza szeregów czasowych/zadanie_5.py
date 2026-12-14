# Author: Dawid Krysa
# Repository: https://github.com/dawidkrysa/WSB-Merito

import matplotlib.pyplot as plt
import numpy as np

# Building Contracts. The values of Alabama building contracts (in $ millions)
# for a 12-month period follow.
#
# a. Construct a time series plot. What type of pattern exists in the data?
# b. Compare the three-month moving average approach with the exponential
#    smoothing forecast using alpha = .2. Which provides more accurate
#    forecasts based on MSE?
# c. What is the forecast for the next month?

# Month number
month = np.arange(1, 13)

# Value of building contracts in $ millions
contracts_m = np.array(
    [
        240,
        350,
        230,
        260,
        280,
        320,
        220,
        310,
        240,
        310,
        240,
        230,
    ]
)

# Forecast parameters
window = 3  # moving average period
alpha = 0.2  # exponential smoothing constant
n = len(contracts_m)


print("""---------------------------------------------------------------
a. Construct a time series plot. What type of pattern exists
   in the data?
---------------------------------------------------------------""")
mean_value = contracts_m.mean()

plt.plot(month, contracts_m, marker="o")
plt.axhline(mean_value, linestyle="--", color="gray")
plt.title("Alabama building contracts ($ millions)")
plt.xlabel("Month")
plt.ylabel("Value ($ millions)")
plt.show()

print(f"""Mean: {mean_value:.2f}, min: {contracts_m.min()}, max: {contracts_m.max()}
The plot shows a horizontal pattern: values fluctuate randomly
around a constant mean ({mean_value:.2f}), with no clear trend
or seasonality.""")

print("""
---------------------------------------------------------------
b. Compare the three-month moving average approach with the
   exponential smoothing forecast using alpha = .2. Which
   provides more accurate forecasts based on MSE?
---------------------------------------------------------------""")
# --- Three-month moving average ---
# Forecast for month t = mean of months t-3, t-2, t-1 (from month 4 onward)
ma = np.array([contracts_m[t - window : t].mean() for t in range(window, n)])
ma_mse = np.mean((contracts_m[window:] - ma) ** 2)

# --- Exponential smoothing ---
# F2 = Y1, F(t+1) = alpha * Y(t) + (1 - alpha) * F(t)
es = [contracts_m[0]]
for y in contracts_m[1:-1]:
    es.append(alpha * y + (1 - alpha) * es[-1])
es_mse = np.mean((contracts_m[1:] - es) ** 2)

print(f"""MSE three-month moving average: {ma_mse:.2f}
MSE exponential smoothing (alpha = {alpha}): {es_mse:.2f}
The three-month moving average has the lower MSE, so it provides
more accurate forecasts.""")

print("""
---------------------------------------------------------------
c. What is the forecast for the next month?
---------------------------------------------------------------""")
ma_next = contracts_m[-window:].mean()
es_next = alpha * contracts_m[-1] + (1 - alpha) * es[-1]

print(f"""Moving average forecast for month 13: {ma_next:.2f} $ millions
Exponential smoothing forecast for month 13: {es_next:.2f} $ millions""")
