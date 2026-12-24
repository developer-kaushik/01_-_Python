# ============================================================
# 🐍 PYTHON STATISTICS MODULE — COMPLETE ALL-IN-ONE
# ============================================================
#
# import statistics
#
# Topics:
# 1️⃣ Import
# 2️⃣ Mean
# 3️⃣ Geometric Mean
# 4️⃣ Harmonic Mean
# 5️⃣ Median
# 6️⃣ Median Low
# 7️⃣ Median High
# 8️⃣ Median Grouped
# 9️⃣ Mode
# 🔟 Multimode
# 1️⃣1️⃣ Quantiles
# 1️⃣2️⃣ Variance
# 1️⃣3️⃣ Standard Deviation
# 1️⃣4️⃣ Population vs Sample
# 1️⃣5️⃣ Covariance
# 1️⃣6️⃣ Correlation
# 1️⃣7️⃣ Linear Regression
# 1️⃣8️⃣ Frequency / Weights
# 1️⃣9️⃣ Practical Examples
# 2️⃣0️⃣ Cheat Sheet
#
# ============================================================


import statistics


# ============================================================
# 1️⃣ CHECK MODULE
# ============================================================

print("📊 Statistics module:", statistics)


# ============================================================
# 2️⃣ DATASET
# ============================================================

data = [
    10,
    20,
    30,
    40,
    50
]

print("📦 Data:", data)


# ============================================================
# 3️⃣ MEAN — arithmetic_mean()
# ============================================================

data = [
    10,
    20,
    30,
    40,
    50
]

result = statistics.mean(data)

print("📈 Mean:", result)


# ============================================================
# 4️⃣ fmean()
# ============================================================
# Fast floating-point arithmetic mean

result = statistics.fmean(data)

print("⚡ fmean:", result)


# ============================================================
# 5️⃣ MEAN WITH FLOATS
# ============================================================

data = [
    10.5,
    20.5,
    30.5
]

print(
    "📈 Mean:",
    statistics.mean(data)
)


# ============================================================
# 6️⃣ GEOMETRIC MEAN
# ============================================================
# Useful when values multiply/grow proportionally.

data = [
    2,
    8
]

result = statistics.geometric_mean(data)

print(
    "📐 Geometric mean:",
    result
)


# ============================================================
# 7️⃣ GEOMETRIC MEAN — GROWTH EXAMPLE
# ============================================================

growth = [
    1.10,
    1.20,
    1.15
]

result = statistics.geometric_mean(growth)

print(
    "📈 Geometric growth factor:",
    result
)


# ============================================================
# 8️⃣ HARMONIC MEAN
# ============================================================
# Useful for rates, speeds, ratios.

data = [
    10,
    20
]

result = statistics.harmonic_mean(data)

print(
    "⚡ Harmonic mean:",
    result
)


# ============================================================
# 9️⃣ HARMONIC MEAN — SPEED EXAMPLE
# ============================================================

speeds = [
    60,
    40
]

average_speed = statistics.harmonic_mean(
    speeds
)

print(
    "🚗 Average speed:",
    average_speed
)


# ============================================================
# 🔟 MEDIAN
# ============================================================

data = [
    10,
    20,
    30,
    40,
    50
]

result = statistics.median(data)

print(
    "🎯 Median:",
    result
)


# ============================================================
# 1️⃣1️⃣ MEDIAN WITH EVEN NUMBER OF VALUES
# ============================================================

data = [
    10,
    20,
    30,
    40
]

result = statistics.median(data)

print(
    "🎯 Median:",
    result
)


# ============================================================
# 1️⃣2️⃣ MEDIAN LOW
# ============================================================
# For even-sized data:
# chooses the lower middle value.

data = [
    10,
    20,
    30,
    40
]

result = statistics.median_low(data)

print(
    "⬇️ Median low:",
    result
)


# ============================================================
# 1️⃣3️⃣ MEDIAN HIGH
# ============================================================
# For even-sized data:
# chooses the higher middle value.

result = statistics.median_high(data)

print(
    "⬆️ Median high:",
    result
)


# ============================================================
# 1️⃣4️⃣ MEDIAN GROUPED
# ============================================================
# Estimates median from grouped continuous data.

data = [
    10,
    10,
    20,
    20,
    20,
    30,
    30,
    40
]

result = statistics.median_grouped(data)

print(
    "📊 Grouped median:",
    result
)


# ============================================================
# 1️⃣5️⃣ MODE
# ============================================================
# Most common value.

data = [
    1,
    2,
    2,
    3,
    4
]

result = statistics.mode(data)

print(
    "🏆 Mode:",
    result
)


# ============================================================
# 1️⃣6️⃣ MODE — STRINGS
# ============================================================

data = [
    "Python",
    "JavaScript",
    "Python",
    "Java",
    "Python"
]

result = statistics.mode(data)

print(
    "🏆 Most common language:",
    result
)


# ============================================================
# 1️⃣7️⃣ MULTIMODE
# ============================================================
# Returns ALL modes when multiple values are equally common.

data = [
    1,
    1,
    2,
    2,
    3
]

result = statistics.multimode(data)

print(
    "🏆 All modes:",
    result
)


# ============================================================
# 1️⃣8️⃣ MULTIMODE — STRINGS
# ============================================================

colors = [
    "red",
    "blue",
    "red",
    "blue",
    "green"
]

print(
    "🎨 Modes:",
    statistics.multimode(colors)
)


# ============================================================
# 1️⃣9️⃣ QUANTILES
# ============================================================
# Divide data into intervals.

data = [
    10,
    20,
    30,
    40,
    50,
    60,
    70,
    80
]

result = statistics.quantiles(
    data,
    n=4
)

print(
    "📊 Quartiles:",
    result
)


# ============================================================
# 2️⃣0️⃣ QUARTILES
# ============================================================

data = [
    10,
    20,
    30,
    40,
    50,
    60,
    70,
    80
]

q1, q2, q3 = statistics.quantiles(
    data,
    n=4
)

print("Q1:", q1)
print("Q2:", q2)
print("Q3:", q3)


# ============================================================
# 2️⃣1️⃣ DECILES
# ============================================================

data = list(
    range(1, 101)
)

deciles = statistics.quantiles(
    data,
    n=10
)

print(
    "📊 Deciles:",
    deciles
)


# ============================================================
# 2️⃣2️⃣ PERCENTILE-LIKE QUANTILE
# ============================================================

data = list(
    range(1, 101)
)

percentile_90 = statistics.quantiles(
    data,
    n=100
)[89]

print(
    "📈 Approx 90th percentile:",
    percentile_90
)


# ============================================================
# 2️⃣3️⃣ SAMPLE VARIANCE
# ============================================================
# variance of a sample

data = [
    10,
    20,
    30,
    40,
    50
]

result = statistics.variance(data)

print(
    "📊 Sample variance:",
    result
)


# ============================================================
# 2️⃣4️⃣ POPULATION VARIANCE
# ============================================================

result = statistics.pvariance(data)

print(
    "🌍 Population variance:",
    result
)


# ============================================================
# 2️⃣5️⃣ SAMPLE STANDARD DEVIATION
# ============================================================

result = statistics.stdev(data)

print(
    "📐 Sample standard deviation:",
    result
)


# ============================================================
# 2️⃣6️⃣ POPULATION STANDARD DEVIATION
# ============================================================

result = statistics.pstdev(data)

print(
    "🌍 Population std dev:",
    result
)


# ============================================================
# 2️⃣7️⃣ VARIANCE FROM PRE-CALCULATED MEAN
# ============================================================

data = [
    10,
    20,
    30,
    40,
    50
]

mean_value = statistics.mean(data)

result = statistics.variance(
    data,
    xbar=mean_value
)

print(
    "📊 Variance using xbar:",
    result
)


# ============================================================
# 2️⃣8️⃣ STDEV FROM PRE-CALCULATED MEAN
# ============================================================

result = statistics.stdev(
    data,
    xbar=mean_value
)

print(
    "📐 Stdev using xbar:",
    result
)


# ============================================================
# 2️⃣9️⃣ POPULATION VARIANCE WITH PRE-CALCULATED MEAN
# ============================================================

result = statistics.pvariance(
    data,
    mu=mean_value
)

print(
    "🌍 Population variance:",
    result
)


# ============================================================
# 3️⃣0️⃣ POPULATION STDEV WITH MEAN
# ============================================================

result = statistics.pstdev(
    data,
    mu=mean_value
)

print(
    "🌍 Population stdev:",
    result
)


# ============================================================
# 3️⃣1️⃣ COVARIANCE
# ============================================================
# Measures how two variables move together.

x = [
    1,
    2,
    3,
    4,
    5
]

y = [
    2,
    4,
    6,
    8,
    10
]

result = statistics.covariance(
    x,
    y
)

print(
    "🔗 Covariance:",
    result
)


# ============================================================
# 3️⃣2️⃣ COVARIANCE — NEGATIVE RELATION
# ============================================================

x = [
    1,
    2,
    3,
    4,
    5
]

y = [
    10,
    8,
    6,
    4,
    2
]

result = statistics.covariance(
    x,
    y
)

print(
    "🔗 Negative covariance:",
    result
)


# ============================================================
# 3️⃣3️⃣ CORRELATION
# ============================================================
# Measures linear relationship.
# Result is between -1 and +1.

x = [
    1,
    2,
    3,
    4,
    5
]

y = [
    2,
    4,
    6,
    8,
    10
]

result = statistics.correlation(
    x,
    y
)

print(
    "🔗 Correlation:",
    result
)


# ============================================================
# 3️⃣4️⃣ NEGATIVE CORRELATION
# ============================================================

x = [
    1,
    2,
    3,
    4,
    5
]

y = [
    10,
    8,
    6,
    4,
    2
]

result = statistics.correlation(
    x,
    y
)

print(
    "🔗 Negative correlation:",
    result
)


# ============================================================
# 3️⃣5️⃣ WEAK CORRELATION
# ============================================================

x = [
    1,
    2,
    3,
    4,
    5
]

y = [
    5,
    1,
    4,
    2,
    3
]

result = statistics.correlation(
    x,
    y
)

print(
    "🔗 Weak correlation:",
    result
)


# ============================================================
# 3️⃣6️⃣ PEARSON CORRELATION
# ============================================================
# Default method.

x = [
    1,
    2,
    3,
    4,
    5
]

y = [
    2,
    4,
    5,
    8,
    10
]

result = statistics.correlation(
    x,
    y,
    method="linear"
)

print(
    "📈 Pearson correlation:",
    result
)


# ============================================================
# 3️⃣7️⃣ SPEARMAN CORRELATION
# ============================================================
# Useful for ranked / monotonic relationships.

x = [
    1,
    2,
    3,
    4,
    5
]

y = [
    5,
    1,
    4,
    2,
    3
]

result = statistics.correlation(
    x,
    y,
    method="ranked"
)

print(
    "📊 Spearman-like ranked correlation:",
    result
)


# ============================================================
# 3️⃣8️⃣ LINEAR REGRESSION
# ============================================================
# Returns slope, intercept, rvalue, pvalue, stderr.

x = [
    1,
    2,
    3,
    4,
    5
]

y = [
    2,
    4,
    6,
    8,
    10
]

result = statistics.linear_regression(
    x,
    y
)

print(
    "📈 Regression:",
    result
)


# ============================================================
# 3️⃣9️⃣ LINEAR REGRESSION VALUES
# ============================================================

result = statistics.linear_regression(
    x,
    y
)

print(
    "Slope:",
    result.slope
)

print(
    "Intercept:",
    result.intercept
)


# ============================================================
# 4️⃣0️⃣ PREDICTION USING REGRESSION
# ============================================================

slope = result.slope
intercept = result.intercept

new_x = 10

prediction = (
    slope * new_x
    + intercept
)

print(
    "🔮 Prediction:",
    prediction
)


# ============================================================
# 4️⃣1️⃣ MEAN OF FREQUENCY DATA
# ============================================================
# Use repeated data to represent frequency.

data = [
    10,
    10,
    10,
    20,
    20,
    30
]

print(
    "📈 Mean:",
    statistics.mean(data)
)


# ============================================================
# 4️⃣2️⃣ FREQUENCY TABLE
# ============================================================

values = [
    10,
    20,
    30
]

frequencies = [
    3,
    2,
    1
]

expanded = []

for value, frequency in zip(
    values,
    frequencies
):

    expanded.extend(
        [value] * frequency
    )

print(
    "📦 Expanded data:",
    expanded
)

print(
    "📈 Mean:",
    statistics.mean(expanded)
)


# ============================================================
# 4️⃣3️⃣ WEIGHTED MEAN
# ============================================================
# fmean() supports weights.

values = [
    10,
    20,
    30
]

weights = [
    1,
    2,
    3
]

result = statistics.fmean(
    values,
    weights=weights
)

print(
    "⚖️ Weighted mean:",
    result
)


# ============================================================
# 4️⃣4️⃣ WEIGHTED MEAN — REAL EXAMPLE
# ============================================================

marks = [
    80,
    90,
    70
]

weights = [
    2,
    3,
    1
]

weighted_average = statistics.fmean(
    marks,
    weights=weights
)

print(
    "🎓 Weighted marks:",
    weighted_average
)


# ============================================================
# 4️⃣5️⃣ DATASET SUMMARY
# ============================================================

data = [
    12,
    15,
    18,
    20,
    22,
    25,
    30,
    35,
    40
]

print("📦 Data:", data)
print("📈 Mean:", statistics.mean(data))
print("🎯 Median:", statistics.median(data))
print("🏆 Mode:", statistics.multimode(data))
print("📊 Variance:", statistics.variance(data))
print("📐 Std dev:", statistics.stdev(data))


# ============================================================
# 4️⃣6️⃣ STUDENT SCORE ANALYSIS
# ============================================================

scores = [
    78,
    85,
    92,
    67,
    88,
    95,
    73
]

average = statistics.mean(scores)
median = statistics.median(scores)
std = statistics.stdev(scores)

print("🎓 Average:", average)
print("🎯 Median:", median)
print("📐 Std dev:", std)


# ============================================================
# 4️⃣7️⃣ CHECK ABOVE AVERAGE
# ============================================================

scores = [
    50,
    60,
    70,
    80,
    90
]

average = statistics.mean(scores)

above_average = [
    score
    for score in scores
    if score > average
]

print(
    "⬆️ Above average:",
    above_average
)


# ============================================================
# 4️⃣8️⃣ BELOW AVERAGE
# ============================================================

below_average = [
    score
    for score in scores
    if score < average
]

print(
    "⬇️ Below average:",
    below_average
)


# ============================================================
# 4️⃣9️⃣ OUTLIER DETECTION USING STD DEV
# ============================================================

data = [
    10,
    11,
    12,
    13,
    14,
    100
]

mean_value = statistics.mean(data)
std_value = statistics.stdev(data)

outliers = [
    value
    for value in data
    if abs(value - mean_value)
    > 2 * std_value
]

print(
    "🚨 Possible outliers:",
    outliers
)


# ============================================================
# 5️⃣0️⃣ Z-SCORE
# ============================================================

value = 85

data = [
    50,
    60,
    70,
    80,
    90,
    100
]

mean_value = statistics.mean(data)
std_value = statistics.stdev(data)

z_score = (
    value - mean_value
) / std_value

print(
    "📐 Z-score:",
    z_score
)


# ============================================================
# 5️⃣1️⃣ COEFFICIENT OF VARIATION
# ============================================================

data = [
    90,
    100,
    110,
    120,
    130
]

mean_value = statistics.mean(data)
std_value = statistics.stdev(data)

cv = (
    std_value /
    mean_value
) * 100

print(
    "📊 Coefficient of variation:",
    cv,
    "%"
)


# ============================================================
# 5️⃣2️⃣ RANGE
# ============================================================
# Not a statistics module function.
# Built using max() and min().

data = [
    10,
    20,
    30,
    40,
    50
]

data_range = (
    max(data) -
    min(data)
)

print(
    "📏 Range:",
    data_range
)


# ============================================================
# 5️⃣3️⃣ IQR — INTERQUARTILE RANGE
# ============================================================

data = [
    10,
    20,
    30,
    40,
    50,
    60,
    70,
    80
]

q1, _, q3 = statistics.quantiles(
    data,
    n=4
)

iqr = q3 - q1

print(
    "📊 IQR:",
    iqr
)


# ============================================================
# 5️⃣4️⃣ OUTLIERS USING IQR
# ============================================================

data = [
    10,
    11,
    12,
    13,
    14,
    15,
    100
]

q1, _, q3 = statistics.quantiles(
    data,
    n=4
)

iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

outliers = [
    value
    for value in data
    if (
        value < lower_bound
        or value > upper_bound
    )
]

print(
    "🚨 IQR outliers:",
    outliers
)


# ============================================================
# 5️⃣5️⃣ MEDIAN vs MEAN
# ============================================================

data = [
    10,
    20,
    30,
    40,
    1000
]

print(
    "📈 Mean:",
    statistics.mean(data)
)

print(
    "🎯 Median:",
    statistics.median(data)
)


# ============================================================
# 5️⃣6️⃣ DIFFERENT TYPES OF AVERAGE
# ============================================================

data = [
    10,
    20,
    40
]

print(
    "📈 Arithmetic:",
    statistics.mean(data)
)

print(
    "📐 Geometric:",
    statistics.geometric_mean(data)
)

print(
    "⚡ Harmonic:",
    statistics.harmonic_mean(data)
)


# ============================================================
# 5️⃣7️⃣ DATA SORTING BEFORE ANALYSIS
# ============================================================

data = [
    50,
    10,
    40,
    20,
    30
]

sorted_data = sorted(data)

print(
    "🔢 Sorted:",
    sorted_data
)

print(
    "🎯 Median:",
    statistics.median(sorted_data)
)


# ============================================================
# 5️⃣8️⃣ EMPTY DATA HANDLING
# ============================================================

data = []

try:

    print(
        statistics.mean(data)
    )

except statistics.StatisticsError as error:

    print(
        "❌ Statistics error:",
        error
    )


# ============================================================
# 5️⃣9️⃣ SINGLE VALUE VARIANCE
# ============================================================

data = [10]

try:

    print(
        statistics.variance(data)
    )

except statistics.StatisticsError as error:

    print(
        "❌ Variance error:",
        error
    )


# ============================================================
# 6️⃣0️⃣ REAL-WORLD SALES ANALYSIS
# ============================================================

sales = [
    1200,
    1500,
    1350,
    1800,
    2100,
    1600,
    1450
]

average_sales = statistics.mean(sales)
median_sales = statistics.median(sales)
sales_std = statistics.stdev(sales)

print(
    "💰 Average sales:",
    average_sales
)

print(
    "🎯 Median sales:",
    median_sales
)

print(
    "📐 Sales std dev:",
    sales_std
)


# ============================================================
# 6️⃣1️⃣ REAL-WORLD RESPONSE TIME
# ============================================================

response_times = [
    120,
    130,
    125,
    140,
    500,
    135
]

print(
    "🌐 Average response:",
    statistics.mean(response_times),
    "ms"
)

print(
    "🌐 Median response:",
    statistics.median(response_times),
    "ms"
)


# ============================================================
# 6️⃣2️⃣ REAL-WORLD AGE ANALYSIS
# ============================================================

ages = [
    18,
    22,
    25,
    25,
    30,
    35,
    40
]

print(
    "👥 Average age:",
    statistics.mean(ages)
)

print(
    "👥 Median age:",
    statistics.median(ages)
)

print(
    "👥 Mode age:",
    statistics.mode(ages)
)


# ============================================================
# 6️⃣3️⃣ REAL-WORLD TEMPERATURE
# ============================================================

temperatures = [
    28,
    30,
    31,
    29,
    35,
    40,
    33
]

print(
    "🌡️ Mean:",
    statistics.mean(temperatures)
)

print(
    "🌡️ Median:",
    statistics.median(temperatures)
)

print(
    "🌡️ Std dev:",
    statistics.stdev(temperatures)
)


# ============================================================
# 6️⃣4️⃣ SIMPLE DESCRIPTIVE STATISTICS FUNCTION
# ============================================================

def describe(data):

    return {
        "count": len(data),
        "mean": statistics.mean(data),
        "median": statistics.median(data),
        "min": min(data),
        "max": max(data),
        "variance": statistics.variance(data),
        "std_dev": statistics.stdev(data)
    }


data = [
    10,
    20,
    30,
    40,
    50
]

print(
    "📊 Description:",
    describe(data)
)


# ============================================================
# 6️⃣5️⃣ FULL DATA ANALYSIS FUNCTION
# ============================================================

def analyze(data):

    result = {
        "count": len(data),
        "mean": statistics.mean(data),
        "fmean": statistics.fmean(data),
        "median": statistics.median(data),
        "modes": statistics.multimode(data),
        "min": min(data),
        "max": max(data),
        "range": max(data) - min(data)
    }

    if len(data) >= 2:

        result["variance"] = (
            statistics.variance(data)
        )

        result["stdev"] = (
            statistics.stdev(data)
        )

    return result


data = [
    10,
    20,
    20,
    30,
    40
]

print(
    "📊 Analysis:",
    analyze(data)
)


# ============================================================
# 6️⃣6️⃣ CORRELATION REAL-WORLD EXAMPLE
# ============================================================

study_hours = [
    1,
    2,
    3,
    4,
    5
]

exam_scores = [
    50,
    55,
    65,
    75,
    90
]

correlation = statistics.correlation(
    study_hours,
    exam_scores
)

print(
    "📚 Study vs Score:",
    correlation
)


# ============================================================
# 6️⃣7️⃣ REGRESSION REAL-WORLD EXAMPLE
# ============================================================

hours = [
    1,
    2,
    3,
    4,
    5
]

scores = [
    50,
    55,
    65,
    75,
    90
]

model = statistics.linear_regression(
    hours,
    scores
)

future_hours = 6

predicted_score = (
    model.slope * future_hours
    + model.intercept
)

print(
    "🔮 Predicted score:",
    predicted_score
)


# ============================================================
# 6️⃣8️⃣ NORMAL-LIKE DATA
# ============================================================

data = [
    48,
    49,
    50,
    50,
    51,
    52,
    50,
    49,
    51
]

print(
    "📈 Mean:",
    statistics.mean(data)
)

print(
    "🎯 Median:",
    statistics.median(data)
)

print(
    "📐 Std dev:",
    statistics.stdev(data)
)


# ============================================================
# 6️⃣9️⃣ POPULATION DATA EXAMPLE
# ============================================================

population = [
    10,
    20,
    30,
    40,
    50
]

print(
    "🌍 Population variance:",
    statistics.pvariance(population)
)

print(
    "🌍 Population std:",
    statistics.pstdev(population)
)


# ============================================================
# 7️⃣0️⃣ SAMPLE DATA EXAMPLE
# ============================================================

sample = [
    10,
    20,
    30,
    40,
    50
]

print(
    "🎯 Sample variance:",
    statistics.variance(sample)
)

print(
    "🎯 Sample std:",
    statistics.stdev(sample)
)


# ============================================================
# 🧠 STATISTICS CHEAT SHEET
# ============================================================

"""
🐍 PYTHON statistics MODULE
===========================


📈 CENTRAL TENDENCY
-------------------

statistics.mean(data)
    → Arithmetic mean

statistics.fmean(data)
    → Floating-point mean

statistics.geometric_mean(data)
    → Geometric mean

statistics.harmonic_mean(data)
    → Harmonic mean


🎯 MEDIAN
---------

statistics.median(data)
    → Middle value

statistics.median_low(data)
    → Lower middle

statistics.median_high(data)
    → Higher middle

statistics.median_grouped(data)
    → Grouped-data median estimate


🏆 MODE
-------

statistics.mode(data)
    → One most-common value

statistics.multimode(data)
    → All most-common values


📊 QUANTILES
------------

statistics.quantiles(
    data,
    n=4
)

n=4
→ quartiles

n=10
→ deciles

n=100
→ percentile boundaries


📐 VARIANCE
-----------

statistics.variance(data)
    → Sample variance

statistics.pvariance(data)
    → Population variance


📏 STANDARD DEVIATION
---------------------

statistics.stdev(data)
    → Sample standard deviation

statistics.pstdev(data)
    → Population standard deviation


🔗 RELATIONSHIP
---------------

statistics.covariance(x, y)
    → Covariance

statistics.correlation(x, y)
    → Correlation

statistics.linear_regression(x, y)
    → Linear regression


⚖️ WEIGHTS
----------

statistics.fmean(
    values,
    weights=weights
)

    → Weighted mean


📊 COMMON MANUAL METRICS
------------------------

Range
= max(data) - min(data)

IQR
= Q3 - Q1

Z-score
= (x - mean) / standard_deviation

Coefficient of Variation
= std / mean × 100


🔥 MEAN TYPES
-------------

Arithmetic
→ normal average

Geometric
→ multiplication / growth

Harmonic
→ rates / speeds


⚠️ IMPORTANT
-------------

1️⃣ mean()
   → average

2️⃣ median()
   → middle value

3️⃣ mode()
   → most frequent value

4️⃣ multimode()
   → all tied modes

5️⃣ variance()
   → SAMPLE variance

6️⃣ pvariance()
   → POPULATION variance

7️⃣ stdev()
   → SAMPLE standard deviation

8️⃣ pstdev()
   → POPULATION standard deviation

9️⃣ covariance()
   → how variables move together

🔟 correlation()
   → strength/direction of linear relationship

1️⃣1️⃣ linear_regression()
   → straight-line model

1️⃣2️⃣ quantiles()
   → divide ordered data into intervals


🚀 CORE FLOW

              📦 DATA
                 │
                 ↓
          📊 DESCRIPTIVE STATS
                 │
       ┌─────────┼─────────┐
       ↓         ↓         ↓
     Mean     Median     Mode
       │         │         │
       └─────────┼─────────┘
                 ↓
           📐 VARIABILITY
                 │
        ┌────────┴────────┐
        ↓                 ↓
     Variance             Std
        │                 │
        └────────┬────────┘
                 ↓
            📊 QUANTILES
                 │
                 ↓
              🔗 RELATION
                 │
          ┌──────┴──────┐
          ↓             ↓
    Correlation     Regression


🎯 REAL-WORLD USES
------------------
🎓 Exam analysis
💰 Sales analysis
🌐 API latency analysis
👥 User demographics
🌡️ Temperature analysis
📊 A/B test analysis
📈 Business metrics
🧪 Scientific data
🤖 ML preprocessing
"""