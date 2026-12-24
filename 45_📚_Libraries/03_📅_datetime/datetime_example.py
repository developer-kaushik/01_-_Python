# ============================================================
# 🐍 PYTHON DATETIME MODULE — COMPLETE ALL-IN-ONE
# ============================================================
#
# import datetime
# from datetime import date, time, datetime, timedelta, timezone
#
# Topics:
# 1️⃣ Import
# 2️⃣ Current Date
# 3️⃣ Current Time
# 4️⃣ Current Date + Time
# 5️⃣ date object
# 6️⃣ time object
# 7️⃣ datetime object
# 8️⃣ Accessing Components
# 9️⃣ Creating Dates
# 🔟 Creating Times
# 1️⃣1️⃣ Creating Datetimes
# 1️⃣2️⃣ timedelta
# 1️⃣3️⃣ Date Arithmetic
# 1️⃣4️⃣ Time Arithmetic
# 1️⃣5️⃣ Date Comparison
# 1️⃣6️⃣ Formatting
# 1️⃣7️⃣ Parsing Strings
# 1️⃣8️⃣ ISO Format
# 1️⃣9️⃣ Timestamp
# 2️⃣0️⃣ Unix Time
# 2️⃣1️⃣ Weekday
# 2️⃣2️⃣ Calendar Calculations
# 2️⃣3️⃣ Timezone
# 2️⃣4️⃣ UTC
# 2️⃣5️⃣ Practical Examples
#
# ============================================================


import datetime


# ============================================================
# 1️⃣ IMPORT
# ============================================================

print(datetime)


# ============================================================
# 2️⃣ CURRENT DATE
# ============================================================

today = datetime.date.today()

print("📅 Today:", today)


# ============================================================
# 3️⃣ CURRENT DATE + TIME
# ============================================================

now = datetime.datetime.now()

print("🕐 Now:", now)


# ============================================================
# 4️⃣ CURRENT UTC DATETIME
# ============================================================

utc_now = datetime.datetime.now(datetime.timezone.utc)

print("🌍 UTC:", utc_now)


# ============================================================
# 5️⃣ DATE OBJECT
# ============================================================

from datetime import date

today = date.today()

print("📅 Date:", today)
print("Type:", type(today))


# ============================================================
# 6️⃣ CREATE A DATE MANUALLY
# ============================================================

birthday = date(
    2004,
    1,
    27
)

print("🎂 Birthday:", birthday)


# ============================================================
# 7️⃣ DATE COMPONENTS
# ============================================================

d = date(
    2026,
    9,
    11
)

print("Year   :", d.year)
print("Month  :", d.month)
print("Day    :", d.day)


# ============================================================
# 8️⃣ TIME OBJECT
# ============================================================

from datetime import time

t = time(
    14,
    30,
    45
)

print("⏰ Time:", t)


# ============================================================
# 9️⃣ TIME COMPONENTS
# ============================================================

t = time(
    14,
    30,
    45,
    123456
)

print("Hour        :", t.hour)
print("Minute      :", t.minute)
print("Second      :", t.second)
print("Microsecond :", t.microsecond)


# ============================================================
# 🔟 DATETIME OBJECT
# ============================================================

from datetime import datetime

dt = datetime(
    2026,
    9,
    11,
    16,
    30,
    45
)

print("📅🕐 Datetime:", dt)


# ============================================================
# 1️⃣1️⃣ DATETIME COMPONENTS
# ============================================================

print("Year        :", dt.year)
print("Month       :", dt.month)
print("Day         :", dt.day)
print("Hour        :", dt.hour)
print("Minute      :", dt.minute)
print("Second      :", dt.second)
print("Microsecond :", dt.microsecond)


# ============================================================
# 1️⃣2️⃣ DATE FROM DATETIME
# ============================================================

dt = datetime.now()

print("📅 Date part:", dt.date())


# ============================================================
# 1️⃣3️⃣ TIME FROM DATETIME
# ============================================================

dt = datetime.now()

print("⏰ Time part:", dt.time())


# ============================================================
# 1️⃣4️⃣ TODAY()
# ============================================================

print("Today:", datetime.today())


# ============================================================
# 1️⃣5️⃣ NOW()
# ============================================================

print("Now:", datetime.now())


# ============================================================
# 1️⃣6️⃣ UTCNOW()
# ============================================================

# Deprecated in newer Python versions.
# Prefer:
# datetime.now(timezone.utc)

# print(datetime.utcnow())


# ============================================================
# 1️⃣7️⃣ DATETIME FROM DATE + TIME
# ============================================================

my_date = date(
    2026,
    9,
    11
)

my_time = time(
    16,
    30
)

combined = datetime.combine(
    my_date,
    my_time
)

print("🔗 Combined:", combined)


# ============================================================
# 1️⃣8️⃣ TIMESTAMP
# ============================================================

dt = datetime.now()

timestamp = dt.timestamp()

print("⏱️ Timestamp:", timestamp)


# ============================================================
# 1️⃣9️⃣ FROM TIMESTAMP
# ============================================================

timestamp = 1750000000

dt = datetime.fromtimestamp(
    timestamp
)

print("📅 From timestamp:", dt)


# ============================================================
# 2️⃣0️⃣ UTC FROM TIMESTAMP
# ============================================================

dt = datetime.fromtimestamp(
    timestamp,
    tz=datetime.timezone.utc
)

print("🌍 UTC from timestamp:", dt)


# ============================================================
# 2️⃣1️⃣ TIMEDelta
# ============================================================

from datetime import timedelta

one_day = timedelta(days=1)

print("1 day:", one_day)


# ============================================================
# 2️⃣2️⃣ DATE + TIMEDELTA
# ============================================================

today = date.today()

tomorrow = today + timedelta(
    days=1
)

yesterday = today - timedelta(
    days=1
)

print("📅 Today    :", today)
print("➡️ Tomorrow :", tomorrow)
print("⬅️ Yesterday:", yesterday)


# ============================================================
# 2️⃣3️⃣ ADD DAYS
# ============================================================

dt = datetime.now()

future = dt + timedelta(
    days=7
)

print("🚀 After 7 days:", future)


# ============================================================
# 2️⃣4️⃣ SUBTRACT DAYS
# ============================================================

dt = datetime.now()

past = dt - timedelta(
    days=7
)

print("⏪ 7 days ago:", past)


# ============================================================
# 2️⃣5️⃣ ADD HOURS
# ============================================================

dt = datetime.now()

future = dt + timedelta(
    hours=5
)

print("⏰ After 5 hours:", future)


# ============================================================
# 2️⃣6️⃣ ADD MINUTES
# ============================================================

dt = datetime.now()

future = dt + timedelta(
    minutes=30
)

print("⏱️ After 30 minutes:", future)


# ============================================================
# 2️⃣7️⃣ ADD SECONDS
# ============================================================

dt = datetime.now()

future = dt + timedelta(
    seconds=60
)

print("⏱️ After 60 seconds:", future)


# ============================================================
# 2️⃣8️⃣ MULTIPLE TIMEDELTA VALUES
# ============================================================

delta = timedelta(
    days=2,
    hours=5,
    minutes=30,
    seconds=20
)

print("⏳ Delta:", delta)


# ============================================================
# 2️⃣9️⃣ DATE DIFFERENCE
# ============================================================

date1 = date(
    2026,
    1,
    1
)

date2 = date(
    2026,
    9,
    11
)

difference = date2 - date1

print("📊 Difference:", difference)
print("Days:", difference.days)


# ============================================================
# 3️⃣0️⃣ DATETIME DIFFERENCE
# ============================================================

dt1 = datetime(
    2026,
    9,
    11,
    10,
    0
)

dt2 = datetime(
    2026,
    9,
    11,
    16,
    30
)

difference = dt2 - dt1

print("⏳ Difference:", difference)
print("Seconds:", difference.total_seconds())


# ============================================================
# 3️⃣1️⃣ TOTAL SECONDS
# ============================================================

delta = timedelta(
    days=1,
    hours=2,
    minutes=30
)

print(
    "Total seconds:",
    delta.total_seconds()
)


# ============================================================
# 3️⃣2️⃣ DATE COMPARISON
# ============================================================

date1 = date(
    2026,
    1,
    1
)

date2 = date(
    2026,
    12,
    31
)

print("date1 < date2 :", date1 < date2)
print("date1 > date2 :", date1 > date2)
print("date1 == date2:", date1 == date2)


# ============================================================
# 3️⃣3️⃣ DATETIME COMPARISON
# ============================================================

dt1 = datetime(
    2026,
    9,
    11,
    10,
    0
)

dt2 = datetime(
    2026,
    9,
    11,
    12,
    0
)

if dt2 > dt1:
    print("➡️ dt2 is later.")


# ============================================================
# 3️⃣4️⃣ FORMAT — strftime()
# ============================================================

dt = datetime.now()

print(
    dt.strftime("%Y-%m-%d")
)

print(
    dt.strftime("%d/%m/%Y")
)

print(
    dt.strftime("%B %d, %Y")
)


# ============================================================
# 3️⃣5️⃣ TIME FORMATTING
# ============================================================

dt = datetime.now()

print(
    dt.strftime("%H:%M:%S")
)


# ============================================================
# 3️⃣6️⃣ COMMON STRFTIME DIRECTIVES
# ============================================================

dt = datetime.now()

print("Year          :", dt.strftime("%Y"))
print("Short year    :", dt.strftime("%y"))
print("Month number  :", dt.strftime("%m"))
print("Month name    :", dt.strftime("%B"))
print("Month short   :", dt.strftime("%b"))
print("Day           :", dt.strftime("%d"))
print("Weekday name  :", dt.strftime("%A"))
print("Weekday short :", dt.strftime("%a"))
print("Hour 24h      :", dt.strftime("%H"))
print("Hour 12h      :", dt.strftime("%I"))
print("Minute        :", dt.strftime("%M"))
print("Second        :", dt.strftime("%S"))
print("AM/PM         :", dt.strftime("%p"))


# ============================================================
# 3️⃣7️⃣ PARSE STRING → DATETIME
# ============================================================

date_string = "2026-09-11 16:30:00"

dt = datetime.strptime(
    date_string,
    "%Y-%m-%d %H:%M:%S"
)

print("🔄 Parsed:", dt)


# ============================================================
# 3️⃣8️⃣ PARSE DATE STRING
# ============================================================

date_string = "11/09/2026"

d = datetime.strptime(
    date_string,
    "%d/%m/%Y"
).date()

print("📅 Parsed date:", d)


# ============================================================
# 3️⃣9️⃣ PARSE TIME STRING
# ============================================================

time_string = "16:30:45"

t = datetime.strptime(
    time_string,
    "%H:%M:%S"
).time()

print("⏰ Parsed time:", t)


# ============================================================
# 4️⃣0️⃣ ISO FORMAT
# ============================================================

dt = datetime.now()

print(
    "ISO:",
    dt.isoformat()
)


# ============================================================
# 4️⃣1️⃣ DATE ISO FORMAT
# ============================================================

d = date.today()

print(
    "Date ISO:",
    d.isoformat()
)


# ============================================================
# 4️⃣2️⃣ TIME ISO FORMAT
# ============================================================

t = time(
    16,
    30,
    45
)

print(
    "Time ISO:",
    t.isoformat()
)


# ============================================================
# 4️⃣3️⃣ FROMISOFORMAT()
# ============================================================

value = "2026-09-11T16:30:45"

dt = datetime.fromisoformat(
    value
)

print(
    "From ISO:",
    dt
)


# ============================================================
# 4️⃣4️⃣ DATE FROM ISO
# ============================================================

value = "2026-09-11"

d = date.fromisoformat(
    value
)

print(
    "Date from ISO:",
    d
)


# ============================================================
# 4️⃣5️⃣ TIME FROM ISO
# ============================================================

value = "16:30:45"

t = time.fromisoformat(
    value
)

print(
    "Time from ISO:",
    t
)


# ============================================================
# 4️⃣6️⃣ WEEKDAY()
# ============================================================

d = date(
    2026,
    9,
    11
)

# Monday = 0
# Sunday = 6

print(
    "Weekday:",
    d.weekday()
)


# ============================================================
# 4️⃣7️⃣ ISOWEEKDAY()
# ============================================================

# Monday = 1
# Sunday = 7

print(
    "ISO weekday:",
    d.isoweekday()
)


# ============================================================
# 4️⃣8️⃣ STRFTIME WEEKDAY NAME
# ============================================================

print(
    "Day:",
    d.strftime("%A")
)


# ============================================================
# 4️⃣9️⃣ ISO CALENDAR
# ============================================================

year, week, weekday = d.isocalendar()

print("ISO Year   :", year)
print("ISO Week   :", week)
print("ISO Weekday:", weekday)


# ============================================================
# 5️⃣0️⃣ REPLACE DATE COMPONENT
# ============================================================

dt = datetime.now()

new_dt = dt.replace(
    year=2030
)

print("Original:", dt)
print("New     :", new_dt)


# ============================================================
# 5️⃣1️⃣ REPLACE TIME COMPONENT
# ============================================================

dt = datetime.now()

new_dt = dt.replace(
    hour=0,
    minute=0,
    second=0,
    microsecond=0
)

print(
    "Midnight:",
    new_dt
)


# ============================================================
# 5️⃣2️⃣ DATE REPLACE
# ============================================================

d = date.today()

new_date = d.replace(
    year=2030
)

print(
    "New date:",
    new_date
)


# ============================================================
# 5️⃣3️⃣ MIN / MAX DATE
# ============================================================

print("Minimum date:", date.min)
print("Maximum date:", date.max)


# ============================================================
# 5️⃣4️⃣ MIN / MAX DATETIME
# ============================================================

print(
    "Minimum datetime:",
    datetime.min
)

print(
    "Maximum datetime:",
    datetime.max
)


# ============================================================
# 5️⃣5️⃣ TIMEZONE — UTC
# ============================================================

from datetime import timezone

utc = timezone.utc

dt = datetime.now(
    utc
)

print(
    "🌍 UTC datetime:",
    dt
)


# ============================================================
# 5️⃣6️⃣ FIXED OFFSET TIMEZONE
# ============================================================

india_timezone = timezone(
    timedelta(hours=5, minutes=30)
)

dt = datetime.now(
    india_timezone
)

print(
    "🇮🇳 India time:",
    dt
)


# ============================================================
# 5️⃣7️⃣ AWARE DATETIME
# ============================================================

dt = datetime.now(
    timezone.utc
)

print(
    "Timezone:",
    dt.tzinfo
)


# ============================================================
# 5️⃣8️⃣ NAIVE DATETIME
# ============================================================

dt = datetime.now()

print(
    "Timezone:",
    dt.tzinfo
)


# ============================================================
# 5️⃣9️⃣ ASTIMEZONE()
# ============================================================

utc_dt = datetime.now(
    timezone.utc
)

india_tz = timezone(
    timedelta(hours=5, minutes=30)
)

india_dt = utc_dt.astimezone(
    india_tz
)

print(
    "🌍 UTC  :",
    utc_dt
)

print(
    "🇮🇳 India:",
    india_dt
)


# ============================================================
# 6️⃣0️⃣ OFFSET
# ============================================================

dt = datetime.now(
    india_tz
)

print(
    "UTC offset:",
    dt.utcoffset()
)


# ============================================================
# 6️⃣1️⃣ DST INFO
# ============================================================

print(
    "DST:",
    dt.dst()
)


# ============================================================
# 6️⃣2️⃣ DATE RANGE
# ============================================================

start = date(
    2026,
    9,
    1
)

end = date(
    2026,
    9,
    5
)

current = start

while current <= end:

    print("📅", current)

    current += timedelta(
        days=1
    )


# ============================================================
# 6️⃣3️⃣ GENERATE NEXT 7 DAYS
# ============================================================

today = date.today()

for i in range(7):

    current = today + timedelta(
        days=i
    )

    print(
        current
    )


# ============================================================
# 6️⃣4️⃣ GENERATE PREVIOUS 7 DAYS
# ============================================================

today = date.today()

for i in range(7):

    current = today - timedelta(
        days=i
    )

    print(
        current
    )


# ============================================================
# 6️⃣5️⃣ AGE CALCULATION
# ============================================================

birth_date = date(
    2000,
    5,
    20
)

today = date.today()

age = today.year - birth_date.year

if (
    today.month,
    today.day
) < (
    birth_date.month,
    birth_date.day
):
    age -= 1

print(
    "🎂 Age:",
    age
)


# ============================================================
# 6️⃣6️⃣ DAYS UNTIL BIRTHDAY
# ============================================================

today = date.today()

birthday = date(
    today.year,
    12,
    25
)

if birthday < today:
    birthday = date(
        today.year + 1,
        12,
        25
    )

days_left = (
    birthday - today
).days

print(
    "🎂 Days until birthday:",
    days_left
)


# ============================================================
# 6️⃣7️⃣ DAYS UNTIL EVENT
# ============================================================

today = date.today()

event_date = date(
    2026,
    12,
    31
)

days_left = (
    event_date - today
).days

print(
    "🚀 Days until event:",
    days_left
)


# ============================================================
# 6️⃣8️⃣ COUNTDOWN
# ============================================================

future = datetime.now() + timedelta(
    days=5,
    hours=4,
    minutes=30
)

remaining = future - datetime.now()

print(
    "⏳ Remaining:",
    remaining
)

print(
    "Seconds:",
    int(
        remaining.total_seconds()
    )
)


# ============================================================
# 6️⃣9️⃣ EXECUTION TIME
# ============================================================

start = datetime.now()

# Example work
total = 0

for i in range(1_000_000):
    total += i

end = datetime.now()

execution_time = end - start

print(
    "⚡ Execution time:",
    execution_time
)


# ============================================================
# 7️⃣0️⃣ FIRST DAY OF MONTH
# ============================================================

today = date.today()

first_day = today.replace(
    day=1
)

print(
    "📅 First day:",
    first_day
)


# ============================================================
# 7️⃣1️⃣ LAST DAY OF MONTH
# ============================================================

import calendar

today = date.today()

last_day_number = calendar.monthrange(
    today.year,
    today.month
)[1]

last_day = today.replace(
    day=last_day_number
)

print(
    "📅 Last day:",
    last_day
)


# ============================================================
# 7️⃣2️⃣ DAYS IN MONTH
# ============================================================

year = 2026
month = 2

days = calendar.monthrange(
    year,
    month
)[1]

print(
    "📅 Days in month:",
    days
)


# ============================================================
# 7️⃣3️⃣ LEAP YEAR
# ============================================================

year = 2028

if calendar.isleap(year):
    print(
        "✅ Leap year"
    )
else:
    print(
        "❌ Not leap year"
    )


# ============================================================
# 7️⃣4️⃣ NUMBER OF LEAP YEARS
# ============================================================

count = calendar.leapdays(
    2000,
    2026
)

print(
    "🔢 Leap years:",
    count
)


# ============================================================
# 7️⃣5️⃣ DATE ORDINAL
# ============================================================

d = date(
    2026,
    9,
    11
)

print(
    "Ordinal:",
    d.toordinal()
)


# ============================================================
# 7️⃣6️⃣ FROM ORDINAL
# ============================================================

ordinal = d.toordinal()

new_date = date.fromordinal(
    ordinal
)

print(
    "📅 From ordinal:",
    new_date
)


# ============================================================
# 7️⃣7️⃣ DATE HASH / DICTIONARY
# ============================================================

dates = {
    date(2026, 1, 1): "New Year",
    date(2026, 8, 15): "Independence Day"
}

print(
    dates[
        date(2026, 1, 1
    )]
)


# ============================================================
# 7️⃣8️⃣ SORT DATES
# ============================================================

dates = [
    date(2026, 5, 10),
    date(2026, 1, 1),
    date(2026, 3, 20),
]

dates.sort()

for d in dates:
    print(
        "📅",
        d
    )


# ============================================================
# 7️⃣9️⃣ SORT DATETIMES
# ============================================================

datetimes = [
    datetime(2026, 9, 11, 18),
    datetime(2026, 9, 11, 10),
    datetime(2026, 9, 11, 14),
]

datetimes.sort()

for dt in datetimes:
    print(
        "🕐",
        dt
    )


# ============================================================
# 8️⃣0️⃣ CHECK TODAY
# ============================================================

given_date = date.today()

if given_date == date.today():
    print(
        "✅ This is today."
    )


# ============================================================
# 8️⃣1️⃣ CHECK WEEKEND
# ============================================================

today = date.today()

if today.weekday() >= 5:
    print(
        "🏖️ Weekend"
    )
else:
    print(
        "💻 Weekday"
    )


# ============================================================
# 8️⃣2️⃣ CHECK PAST / FUTURE
# ============================================================

event_date = date(
    2027,
    1,
    1
)

today = date.today()

if event_date > today:
    print(
        "🚀 Future event"
    )

elif event_date < today:
    print(
        "⏪ Past event"
    )

else:
    print(
        "📍 Today"
    )


# ============================================================
# 8️⃣3️⃣ HUMAN-READABLE DATE
# ============================================================

dt = datetime.now()

formatted = dt.strftime(
    "%A, %B %d, %Y at %I:%M %p"
)

print(
    "📝",
    formatted
)


# ============================================================
# 8️⃣4️⃣ DATABASE-STYLE DATETIME
# ============================================================

dt = datetime.now()

database_value = dt.strftime(
    "%Y-%m-%d %H:%M:%S"
)

print(
    "🗄️ DB datetime:",
    database_value
)


# ============================================================
# 8️⃣5️⃣ JSON / API STYLE ISO DATETIME
# ============================================================

dt = datetime.now(
    timezone.utc
)

api_value = dt.isoformat()

print(
    "🌐 API datetime:",
    api_value
)


# ============================================================
# 8️⃣6️⃣ DATE VALIDATION
# ============================================================

year = 2026
month = 2
day = 30

try:

    valid_date = date(
        year,
        month,
        day
    )

    print(
        "✅ Valid date:",
        valid_date
    )

except ValueError:

    print(
        "❌ Invalid date"
    )


# ============================================================
# 8️⃣7️⃣ DATETIME VALIDATION
# ============================================================

date_string = "2026-02-30"

try:

    dt = datetime.strptime(
        date_string,
        "%Y-%m-%d"
    )

    print(
        "✅ Valid:",
        dt
    )

except ValueError:

    print(
        "❌ Invalid date format/value"
    )


# ============================================================
# 8️⃣8️⃣ TIME COMPARISON
# ============================================================

from datetime import time

opening = time(
    9,
    0
)

closing = time(
    18,
    0
)

current_time = datetime.now().time()

if opening <= current_time <= closing:
    print(
        "🟢 Business is open"
    )
else:
    print(
        "🔴 Business is closed"
    )


# ============================================================
# 8️⃣9️⃣ TIME WITHOUT MICROSECONDS
# ============================================================

dt = datetime.now()

clean_time = dt.replace(
    microsecond=0
)

print(
    "🕐 Clean datetime:",
    clean_time
)


# ============================================================
# 9️⃣0️⃣ ROUND DOWN TO HOUR
# ============================================================

dt = datetime.now()

hour_start = dt.replace(
    minute=0,
    second=0,
    microsecond=0
)

print(
    "🕐 Hour start:",
    hour_start
)


# ============================================================
# 9️⃣1️⃣ ROUND DOWN TO DAY
# ============================================================

dt = datetime.now()

day_start = dt.replace(
    hour=0,
    minute=0,
    second=0,
    microsecond=0
)

print(
    "🌅 Day start:",
    day_start
)


# ============================================================
# 9️⃣2️⃣ START / END OF DAY
# ============================================================

today = date.today()

start_of_day = datetime.combine(
    today,
    time.min
)

end_of_day = datetime.combine(
    today,
    time.max
)

print(
    "🌅 Start:",
    start_of_day
)

print(
    "🌙 End:",
    end_of_day
)


# ============================================================
# 9️⃣3️⃣ NEXT MONDAY
# ============================================================

today = date.today()

days_until_monday = (
    7 - today.weekday()
) % 7

if days_until_monday == 0:
    days_until_monday = 7

next_monday = (
    today +
    timedelta(
        days=days_until_monday
    )
)

print(
    "📅 Next Monday:",
    next_monday
)


# ============================================================
# 9️⃣4️⃣ LAST 30 DAYS
# ============================================================

today = date.today()

for i in range(30):

    d = today - timedelta(
        days=i
    )

    print(
        d
    )


# ============================================================
# 9️⃣5️⃣ NEXT 30 DAYS
# ============================================================

today = date.today()

for i in range(30):

    d = today + timedelta(
        days=i
    )

    print(
        d
    )


# ============================================================
# 9️⃣6️⃣ AGE IN DAYS
# ============================================================

birth_date = date(
    2000,
    5,
    20
)

days_alive = (
    date.today() -
    birth_date
).days

print(
    "🎂 Approx days:",
    days_alive
)


# ============================================================
# 9️⃣7️⃣ SUBSCRIPTION EXPIRY
# ============================================================

subscription_start = date.today()

subscription_end = (
    subscription_start +
    timedelta(
        days=30
    )
)

print(
    "📦 Subscription ends:",
    subscription_end
)


# ============================================================
# 9️⃣8️⃣ CACHE EXPIRY
# ============================================================

created_at = datetime.now()

expires_at = (
    created_at +
    timedelta(
        minutes=15
    )
)

if datetime.now() >= expires_at:
    print(
        "❌ Cache expired"
    )
else:
    print(
        "✅ Cache valid"
    )


# ============================================================
# 9️⃣9️⃣ TOKEN EXPIRY
# ============================================================

issued_at = datetime.now(
    timezone.utc
)

expires_at = (
    issued_at +
    timedelta(
        hours=1
    )
)

print(
    "🔐 Issued:",
    issued_at
)

print(
    "⏳ Expires:",
    expires_at
)


# ============================================================
# 🔟0️⃣ COMPLETE REAL-WORLD EXAMPLE
# ============================================================

print("\n")
print("==============================================")
print("🚀 DATETIME MASTER DEMO")
print("==============================================")


# Current time
now = datetime.now(
    timezone.utc
)

print(
    "🕐 Current UTC:",
    now
)


# User signup
signup = now

# Trial period
trial_end = (
    signup +
    timedelta(
        days=14
    )
)

print(
    "📦 Trial ends:",
    trial_end
)


# Check trial
if datetime.now(
    timezone.utc
) < trial_end:

    print(
        "✅ Trial is active"
    )

else:

    print(
        "❌ Trial expired"
    )


# API format
print(
    "🌐 API:",
    now.isoformat()
)


# Display format
print(
    "🖥️ Display:",
    now.strftime(
        "%d %B %Y, %I:%M %p"
    )
)


# ============================================================
# 🧠 DATETIME CHEAT SHEET
# ============================================================

"""
🐍 PYTHON DATETIME
==================


📅 DATE
-------
date.today()

date(year, month, day)

date.year
date.month
date.day

date.weekday()
date.isoweekday()
date.isocalendar()

date.isoformat()
date.fromisoformat()

date.toordinal()
date.fromordinal()

date.replace()


⏰ TIME
-------
time(hour, minute, second, microsecond)

time.hour
time.minute
time.second
time.microsecond

time.isoformat()
time.fromisoformat()

time.replace()


🕐 DATETIME
-----------
datetime.now()

datetime.today()

datetime(
    year,
    month,
    day,
    hour,
    minute,
    second,
    microsecond
)

datetime.combine(date, time)

datetime.date()
datetime.time()

datetime.timestamp()

datetime.fromtimestamp()

datetime.isoformat()
datetime.fromisoformat()

datetime.strftime()

datetime.strptime()

datetime.replace()


⏳ TIMEDELTA
------------
timedelta(
    days=,
    seconds=,
    microseconds=,
    milliseconds=,
    minutes=,
    hours=,
    weeks=
)

delta.days

delta.seconds

delta.microseconds

delta.total_seconds()


🌍 TIMEZONE
-----------
timezone.utc

timezone(offset)

datetime.now(timezone.utc)

datetime.astimezone()


📝 FORMATTING
-------------
strftime()


🔄 PARSING
----------
strptime()


📐 COMMON FORMAT CODES
----------------------
%Y → 4-digit year
%y → 2-digit year

%m → month number
%B → full month
%b → short month

%d → day

%A → full weekday
%a → short weekday

%H → 24-hour
%I → 12-hour

%M → minute
%S → second

%f → microseconds

%p → AM / PM


➕ DATE ARITHMETIC
------------------
date + timedelta
date - timedelta

datetime + timedelta
datetime - timedelta


🔍 COMPARISON
-------------
date1 < date2
date1 > date2
date1 == date2

datetime1 < datetime2
datetime1 > datetime2


🚀 REAL-WORLD USES
------------------
📅 Birthdays
🎂 Age calculation
⏳ Countdown
📦 Subscription expiry
🔐 Token expiry
🗄️ Database timestamps
🌐 API timestamps
📊 Date ranges
🗓️ Scheduling
🕐 Logs
💻 Execution timing


⚠️ IMPORTANT
-------------
1️⃣ date = date only
2️⃣ time = time only
3️⃣ datetime = date + time
4️⃣ timedelta = duration
5️⃣ timezone = timezone information
6️⃣ strftime = datetime → string
7️⃣ strptime = string → datetime
8️⃣ isoformat = ISO string
9️⃣ fromisoformat = ISO string → object
🔟 Naive datetime has no timezone.
1️⃣1️⃣ Aware datetime has timezone information.
1️⃣2️⃣ Prefer timezone-aware UTC datetimes
    for backend/API timestamps.
1️⃣3️⃣ Do not mix naive and aware datetimes
    in comparisons.


🔥 CORE FLOW

          📅 date
             │
             ├──── today()
             │
             ├──── year/month/day
             │
             └──── timedelta
                     │
                     ↓
          🕐 datetime
             │
      ┌──────┼──────┐
      ↓      ↓      ↓
   format  parse  timestamp
      │      │      │
      ↓      ↓      ↓
 strftime strptime Unix
      │
      ↓
    🌍 timezone
      │
      ↓
   UTC / Local
"""