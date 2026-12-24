# ============================================================
# 🐍 PYTHON RANDOM LIBRARY — COMPLETE ALL-IN-ONE
# ============================================================
#
# import random
#
# Sections:
# 1️⃣ Import
# 2️⃣ Basic Random Numbers
# 3️⃣ Integer Random
# 4️⃣ Float Random
# 5️⃣ Random Choice
# 6️⃣ Multiple Choices
# 7️⃣ Shuffle
# 8️⃣ Sample
# 9️⃣ Seed
# 🔟 Reproducibility
# 1️⃣1️⃣ Random Bytes
# 1️⃣2️⃣ Boolean Random
# 1️⃣3️⃣ Random Strings
# 1️⃣4️⃣ Random Password
# 1️⃣5️⃣ Random IDs
# 1️⃣6️⃣ Probability
# 1️⃣7️⃣ Distributions
# 1️⃣8️⃣ State Management
# 1️⃣9️⃣ Practical Examples
# 2️⃣0️⃣ Cheat Sheet
#
# ============================================================


import random


# ============================================================
# 1️⃣ CHECK MODULE
# ============================================================

print(random)


# ============================================================
# 2️⃣ RANDOM FLOAT — random()
# ============================================================

# Returns:
# 0.0 <= x < 1.0

number = random.random()

print("🎲 Random float:", number)


# ============================================================
# 3️⃣ RANDOM FLOAT — uniform()
# ============================================================

# Random float between a and b

number = random.uniform(10, 20)

print("🎯 Random float 10-20:", number)


# ============================================================
# 4️⃣ RANDOM INTEGER — randint()
# ============================================================

# Both ends INCLUDED

number = random.randint(1, 10)

print("🔢 Random integer:", number)


# ============================================================
# 5️⃣ RANDOM INTEGER — randrange()
# ============================================================

# Stop is EXCLUDED

number = random.randrange(1, 10)

print("🔢 Random range:", number)


# ============================================================
# 6️⃣ randrange() WITH STEP
# ============================================================

number = random.randrange(0, 101, 10)

print("📊 Random step value:", number)


# ============================================================
# 7️⃣ RANDOM EVEN NUMBER
# ============================================================

number = random.randrange(2, 21, 2)

print("🟢 Random even:", number)


# ============================================================
# 8️⃣ RANDOM ODD NUMBER
# ============================================================

number = random.randrange(1, 20, 2)

print("🔵 Random odd:", number)


# ============================================================
# 9️⃣ RANDOM CHOICE — choice()
# ============================================================

fruits = [
    "🍎 Apple",
    "🍌 Banana",
    "🥭 Mango",
    "🍊 Orange"
]

fruit = random.choice(fruits)

print("🍉 Random fruit:", fruit)


# ============================================================
# 🔟 RANDOM CHARACTER
# ============================================================

letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

character = random.choice(letters)

print("🔤 Random character:", character)


# ============================================================
# 1️⃣1️⃣ RANDOM ITEM FROM TUPLE
# ============================================================

colors = ("Red", "Blue", "Green", "Yellow")

print(
    "🎨 Random color:",
    random.choice(colors)
)


# ============================================================
# 1️⃣2️⃣ RANDOM ITEM FROM SET
# ============================================================

numbers = {10, 20, 30, 40}

# Sets are not sequences, so convert first

print(
    "🔢 Random set item:",
    random.choice(tuple(numbers))
)


# ============================================================
# 1️⃣3️⃣ CHOICES — MULTIPLE RANDOM SELECTIONS
# ============================================================

players = [
    "A",
    "B",
    "C",
    "D",
    "E"
]

result = random.choices(
    players,
    k=3
)

print("👥 Choices:", result)


# ============================================================
# 1️⃣4️⃣ CHOICES WITH WEIGHTS
# ============================================================

items = [
    "Common",
    "Rare",
    "Epic",
    "Legendary"
]

weights = [
    70,
    20,
    9,
    1
]

result = random.choices(
    items,
    weights=weights,
    k=10
)

print("🎮 Weighted choices:", result)


# ============================================================
# 1️⃣5️⃣ CHOICE VS CHOICES
# ============================================================

items = ["A", "B", "C"]

print("choice :", random.choice(items))
print("choices:", random.choices(items, k=5))


# ============================================================
# 1️⃣6️⃣ SAMPLE — UNIQUE RANDOM ITEMS
# ============================================================

players = [
    "A",
    "B",
    "C",
    "D",
    "E"
]

selected = random.sample(
    players,
    k=3
)

print("🎯 Unique sample:", selected)


# ============================================================
# 1️⃣7️⃣ SAMPLE WITH COUNTS
# ============================================================

items = [
    "🍎",
    "🍌",
    "🍊"
]

selected = random.sample(
    items,
    counts=[3, 2, 1],
    k=4
)

print("📦 Sample with counts:", selected)


# ============================================================
# 1️⃣8️⃣ SHUFFLE
# ============================================================

cards = [
    "A",
    "B",
    "C",
    "D",
    "E"
]

print("Before:", cards)

random.shuffle(cards)

print("After :", cards)


# ============================================================
# 1️⃣9️⃣ SHUFFLE A COPY
# ============================================================

numbers = [
    1,
    2,
    3,
    4,
    5
]

shuffled = numbers.copy()

random.shuffle(shuffled)

print("Original:", numbers)
print("Shuffled:", shuffled)


# ============================================================
# 2️⃣0️⃣ RANDOM BOOLEAN
# ============================================================

result = random.choice(
    [True, False]
)

print("✅ Random boolean:", result)


# ============================================================
# 2️⃣1️⃣ RANDOM BOOLEAN USING RANDOM()
# ============================================================

result = random.random() < 0.5

print("🎲 Random boolean:", result)


# ============================================================
# 2️⃣2️⃣ RANDOM BYTE
# ============================================================

byte_value = random.getrandbits(8)

print("💾 Random 8-bit number:", byte_value)


# ============================================================
# 2️⃣3️⃣ RANDOM BITS
# ============================================================

bits = random.getrandbits(16)

print("🔢 16 random bits:", bits)


# ============================================================
# 2️⃣4️⃣ RANDOM HEX VALUE
# ============================================================

value = random.getrandbits(32)

hex_value = hex(value)

print("🟣 Random hex:", hex_value)


# ============================================================
# 2️⃣5️⃣ RANDOM BINARY
# ============================================================

value = random.getrandbits(8)

binary_value = bin(value)

print("⚫ Random binary:", binary_value)


# ============================================================
# 2️⃣6️⃣ RANDOM OCTAL
# ============================================================

value = random.getrandbits(8)

octal_value = oct(value)

print("🟠 Random octal:", octal_value)


# ============================================================
# 2️⃣7️⃣ RANDOM STRING
# ============================================================

import string

letters = string.ascii_letters

random_string = "".join(
    random.choice(letters)
    for _ in range(10)
)

print("🔤 Random string:", random_string)


# ============================================================
# 2️⃣8️⃣ RANDOM ALPHANUMERIC STRING
# ============================================================

characters = string.ascii_letters + string.digits

random_string = "".join(
    random.choice(characters)
    for _ in range(12)
)

print("🔐 Random alphanumeric:", random_string)


# ============================================================
# 2️⃣9️⃣ RANDOM PASSWORD
# ============================================================

characters = (
    string.ascii_letters +
    string.digits +
    string.punctuation
)

password = "".join(
    random.choice(characters)
    for _ in range(16)
)

print("🔐 Random password:", password)


# ============================================================
# 3️⃣0️⃣ BETTER PASSWORD LOGIC
# ============================================================

letters = string.ascii_letters
digits = string.digits
symbols = string.punctuation

password = (
    random.choice(letters) +
    random.choice(digits) +
    random.choice(symbols) +
    "".join(
        random.choice(
            letters + digits + symbols
        )
        for _ in range(13)
    )
)

password_list = list(password)

random.shuffle(password_list)

password = "".join(password_list)

print("🔐 Strong-looking password:", password)


# ============================================================
# 3️⃣1️⃣ RANDOM USER ID
# ============================================================

user_id = (
    "USR-" +
    str(random.randint(100000, 999999))
)

print("🆔 User ID:", user_id)


# ============================================================
# 3️⃣2️⃣ RANDOM OTP
# ============================================================

otp = random.randint(
    100000,
    999999
)

print("📱 OTP:", otp)


# ============================================================
# 3️⃣3️⃣ RANDOM PIN
# ============================================================

pin = random.randint(
    1000,
    9999
)

print("🔢 PIN:", pin)


# ============================================================
# 3️⃣4️⃣ RANDOM COLOR
# ============================================================

red = random.randint(0, 255)
green = random.randint(0, 255)
blue = random.randint(0, 255)

print(
    f"🎨 RGB: ({red}, {green}, {blue})"
)


# ============================================================
# 3️⃣5️⃣ RANDOM HEX COLOR
# ============================================================

red = random.randint(0, 255)
green = random.randint(0, 255)
blue = random.randint(0, 255)

hex_color = (
    f"#{red:02X}{green:02X}{blue:02X}"
)

print("🎨 HEX color:", hex_color)


# ============================================================
# 3️⃣6️⃣ SEED — REPRODUCIBLE RANDOMNESS
# ============================================================

random.seed(42)

print("Seeded 1:", random.random())
print("Seeded 2:", random.random())
print("Seeded 3:", random.randint(1, 100))


# ============================================================
# 3️⃣7️⃣ SAME SEED = SAME RESULTS
# ============================================================

random.seed(100)

a = random.randint(1, 100)
b = random.random()

random.seed(100)

c = random.randint(1, 100)
d = random.random()

print("a:", a)
print("c:", c)

print("b:", b)
print("d:", d)


# ============================================================
# 3️⃣8️⃣ REPRODUCIBLE SHUFFLE
# ============================================================

numbers = [
    1,
    2,
    3,
    4,
    5
]

random.seed(10)

random.shuffle(numbers)

print("🔀 Reproducible shuffle:", numbers)


# ============================================================
# 3️⃣9️⃣ RESET SYSTEM RANDOMNESS
# ============================================================

random.seed()

print(
    "🎲 New random value:",
    random.random()
)


# ============================================================
# 4️⃣0️⃣ STATE MANAGEMENT
# ============================================================

# Save current generator state

state = random.getstate()

value1 = random.random()
value2 = random.random()

# Restore state

random.setstate(state)

value3 = random.random()
value4 = random.random()

print("value1:", value1)
print("value3:", value3)

print("value2:", value2)
print("value4:", value4)


# ============================================================
# 4️⃣1️⃣ RANDOM CHOICE FROM RANGE
# ============================================================

number = random.choice(
    range(1, 101)
)

print("🎯 Number:", number)


# ============================================================
# 4️⃣2️⃣ RANDOM DATE-LIKE VALUES
# ============================================================

day = random.randint(1, 28)
month = random.randint(1, 12)
year = random.randint(2020, 2030)

print(
    f"📅 Random date-like value: "
    f"{day:02d}/{month:02d}/{year}"
)


# ============================================================
# 4️⃣3️⃣ FAIR COIN TOSS
# ============================================================

coin = random.choice(
    ["Heads", "Tails"]
)

print("🪙 Coin:", coin)


# ============================================================
# 4️⃣4️⃣ DICE ROLL
# ============================================================

dice = random.randint(1, 6)

print("🎲 Dice:", dice)


# ============================================================
# 4️⃣5️⃣ TWO DICE
# ============================================================

dice1 = random.randint(1, 6)
dice2 = random.randint(1, 6)

total = dice1 + dice2

print("🎲 Dice 1:", dice1)
print("🎲 Dice 2:", dice2)
print("➕ Total:", total)


# ============================================================
# 4️⃣6️⃣ CARD DECK
# ============================================================

suits = [
    "♥",
    "♦",
    "♣",
    "♠"
]

ranks = [
    "A",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9",
    "10",
    "J",
    "Q",
    "K"
]

deck = [
    f"{rank}{suit}"
    for suit in suits
    for rank in ranks
]

random.shuffle(deck)

print("🃏 First card:", deck[0])
print("🃏 Hand:", deck[:5])


# ============================================================
# 4️⃣7️⃣ LOTTERY
# ============================================================

numbers = range(1, 50)

lottery = random.sample(
    list(numbers),
    6
)

lottery.sort()

print("🎟️ Lottery:", lottery)


# ============================================================
# 4️⃣8️⃣ TEAM SELECTION
# ============================================================

players = [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F",
    "G",
    "H"
]

team = random.sample(
    players,
    4
)

print("👥 Selected team:", team)


# ============================================================
# 4️⃣9️⃣ WINNER SELECTION
# ============================================================

players = [
    "Player 1",
    "Player 2",
    "Player 3",
    "Player 4"
]

winner = random.choice(players)

print("🏆 Winner:", winner)


# ============================================================
# 5️⃣0️⃣ WEIGHTED WINNER
# ============================================================

players = [
    "Beginner",
    "Intermediate",
    "Pro"
]

weights = [
    60,
    30,
    10
]

winner = random.choices(
    players,
    weights=weights,
    k=1
)[0]

print("🏆 Weighted winner:", winner)


# ============================================================
# 5️⃣1️⃣ PROBABILITY — 30%
# ============================================================

success = random.random() < 0.30

if success:
    print("✅ Event happened")
else:
    print("❌ Event did not happen")


# ============================================================
# 5️⃣2️⃣ PROBABILITY — 75%
# ============================================================

success = random.random() < 0.75

print("🎯 75% event:", success)


# ============================================================
# 5️⃣3️⃣ RANDOM WALK
# ============================================================

position = 0

for _ in range(10):

    step = random.choice([
        -1,
        1
    ])

    position += step

print("🚶 Final position:", position)


# ============================================================
# 5️⃣4️⃣ RANDOM COORDINATES
# ============================================================

x = random.uniform(
    -100,
    100
)

y = random.uniform(
    -100,
    100
)

print(
    f"📍 Point: ({x:.2f}, {y:.2f})"
)


# ============================================================
# 5️⃣5️⃣ RANDOM PRICE
# ============================================================

price = random.uniform(
    100,
    1000
)

print(
    f"💰 Price: ₹{price:.2f}"
)


# ============================================================
# 5️⃣6️⃣ RANDOM DISCOUNT
# ============================================================

discount = random.randint(
    5,
    50
)

print(
    f"🏷️ Discount: {discount}%"
)


# ============================================================
# 5️⃣7️⃣ RANDOM AGE
# ============================================================

age = random.randint(
    18,
    60
)

print("👤 Random age:", age)


# ============================================================
# 5️⃣8️⃣ RANDOM SCORE
# ============================================================

score = random.randint(
    0,
    100
)

print("📊 Score:", score)


# ============================================================
# 5️⃣9️⃣ RANDOM STATUS
# ============================================================

statuses = [
    "pending",
    "processing",
    "success",
    "failed"
]

status = random.choice(statuses)

print("📦 Status:", status)


# ============================================================
# 6️⃣0️⃣ RANDOM USER PROFILE
# ============================================================

names = [
    "Alex",
    "John",
    "Sara",
    "Maya"
]

countries = [
    "India",
    "USA",
    "Japan",
    "Canada"
]

user = {
    "name": random.choice(names),
    "age": random.randint(18, 50),
    "country": random.choice(countries),
    "score": random.randint(0, 100)
}

print("👤 User:", user)


# ============================================================
# 6️⃣1️⃣ UNIFORM DISTRIBUTION
# ============================================================

values = [
    random.uniform(0, 1)
    for _ in range(5)
]

print("📈 Uniform:", values)


# ============================================================
# 6️⃣2️⃣ NORMAL DISTRIBUTION
# ============================================================

# mean = 100
# standard deviation = 15

value = random.normalvariate(
    100,
    15
)

print(
    "📊 Normal value:",
    value
)


# ============================================================
# 6️⃣3️⃣ NORMAL DISTRIBUTION — GAUSSIAN
# ============================================================

value = random.gauss(
    100,
    15
)

print(
    "📊 Gaussian value:",
    value
)


# ============================================================
# 6️⃣4️⃣ EXPONENTIAL DISTRIBUTION
# ============================================================

value = random.expovariate(
    0.5
)

print(
    "📈 Exponential:",
    value
)


# ============================================================
# 6️⃣5️⃣ TRIANGULAR DISTRIBUTION
# ============================================================

value = random.triangular(
    10,
    20,
    15
)

print(
    "📐 Triangular:",
    value
)


# ============================================================
# 6️⃣6️⃣ BETA DISTRIBUTION
# ============================================================

value = random.betavariate(
    2,
    5
)

print(
    "🧪 Beta:",
    value
)


# ============================================================
# 6️⃣7️⃣ GAMMA DISTRIBUTION
# ============================================================

value = random.gammavariate(
    2,
    2
)

print(
    "🧪 Gamma:",
    value
)


# ============================================================
# 6️⃣8️⃣ LOGNORMAL DISTRIBUTION
# ============================================================

value = random.lognormvariate(
    0,
    1
)

print(
    "📈 Lognormal:",
    value
)


# ============================================================
# 6️⃣9️⃣ PARETO DISTRIBUTION
# ============================================================

value = random.paretovariate(
    2
)

print(
    "📈 Pareto:",
    value
)


# ============================================================
# 7️⃣0️⃣ VON MISES DISTRIBUTION
# ============================================================

value = random.vonmisesvariate(
    0,
    1
)

print(
    "🧭 Von Mises:",
    value
)


# ============================================================
# 7️⃣1️⃣ WEIBULL DISTRIBUTION
# ============================================================

value = random.weibullvariate(
    2,
    5
)

print(
    "📊 Weibull:",
    value
)


# ============================================================
# 7️⃣2️⃣ BINOMIAL-LIKE SIMULATION
# ============================================================

successes = 0

for _ in range(10):

    if random.random() < 0.5:
        successes += 1

print(
    "🎯 Successes:",
    successes
)


# ============================================================
# 7️⃣3️⃣ RANDOM PASSWORD CHARACTER POOL
# ============================================================

letters = string.ascii_letters
digits = string.digits
symbols = "!@#$%^&*"

pool = letters + digits + symbols

password = "".join(
    random.choice(pool)
    for _ in range(12)
)

print("🔐 Password:", password)


# ============================================================
# 7️⃣4️⃣ RANDOM SESSION ID
# ============================================================

characters = (
    string.ascii_lowercase +
    string.digits
)

session_id = "".join(
    random.choice(characters)
    for _ in range(24)
)

print("🪪 Session ID:", session_id)


# ============================================================
# 7️⃣5️⃣ RANDOM SLUG
# ============================================================

words = [
    "python",
    "random",
    "coding",
    "bro"
]

slug = "-".join(
    random.sample(words, 3)
)

print("🔗 Slug:", slug)


# ============================================================
# 7️⃣6️⃣ RANDOM API-LIKE KEY
# ============================================================

characters = (
    string.ascii_letters +
    string.digits
)

api_key = (
    "sk_" +
    "".join(
        random.choice(characters)
        for _ in range(32)
    )
)

print("🔑 API-like key:", api_key)


# ============================================================
# 7️⃣7️⃣ MINI GAME — ROCK PAPER SCISSORS
# ============================================================

choices = [
    "rock",
    "paper",
    "scissors"
]

computer = random.choice(choices)

print("🤖 Computer:", computer)


# ============================================================
# 7️⃣8️⃣ RANDOM TEAM DISTRIBUTION
# ============================================================

players = [
    "A",
    "B",
    "C",
    "D",
    "E",
    "F"
]

random.shuffle(players)

team_a = players[:3]
team_b = players[3:]

print("🅰️ Team A:", team_a)
print("🅱️ Team B:", team_b)


# ============================================================
# 7️⃣9️⃣ RANDOM PAGINATION
# ============================================================

pages = 20

page = random.randint(
    1,
    pages
)

print(
    f"📄 Random page: {page}/{pages}"
)


# ============================================================
# 8️⃣0️⃣ RANDOM ERROR SIMULATION
# ============================================================

if random.random() < 0.10:
    print("🚨 Random error occurred!")
else:
    print("✅ Operation successful.")


# ============================================================
# 8️⃣1️⃣ RANDOM CACHE HIT / MISS
# ============================================================

if random.random() < 0.80:
    print("⚡ Cache HIT")
else:
    print("🐢 Cache MISS")


# ============================================================
# 8️⃣2️⃣ RANDOM AB TEST
# ============================================================

variant = random.choice([
    "A",
    "B"
])

print(
    "🧪 Experiment variant:",
    variant
)


# ============================================================
# 8️⃣3️⃣ RANDOM FEATURE FLAG
# ============================================================

enabled = random.random() < 0.50

print(
    "🚩 Feature enabled:",
    enabled
)


# ============================================================
# 8️⃣4️⃣ RANDOM RETRY DECISION
# ============================================================

should_retry = random.random() < 0.30

print(
    "🔄 Retry:",
    should_retry
)


# ============================================================
# 8️⃣5️⃣ RANDOM TIME-LIKE VALUE
# ============================================================

hour = random.randint(0, 23)
minute = random.randint(0, 59)
second = random.randint(0, 59)

print(
    f"⏰ Random time: "
    f"{hour:02d}:{minute:02d}:{second:02d}"
)


# ============================================================
# 8️⃣6️⃣ RANDOM MATRIX
# ============================================================

matrix = [
    [
        random.randint(0, 9)
        for _ in range(3)
    ]
    for _ in range(3)
]

print("🧮 Random matrix:")

for row in matrix:
    print(row)


# ============================================================
# 8️⃣7️⃣ RANDOM QUIZ QUESTION
# ============================================================

questions = [
    "What is Python?",
    "What is a list?",
    "What is a function?",
    "What is a class?"
]

question = random.choice(questions)

print("❓ Question:", question)


# ============================================================
# 8️⃣8️⃣ RANDOM FLASHCARD
# ============================================================

flashcards = {
    "if": "Conditional statement",
    "for": "Loop",
    "def": "Function",
    "class": "Class"
}

key = random.choice(
    list(flashcards.keys())
)

print(
    f"🧠 {key} → {flashcards[key]}"
)


# ============================================================
# 8️⃣9️⃣ SAMPLE WITHOUT DUPLICATES
# ============================================================

numbers = list(range(1, 11))

selected = random.sample(
    numbers,
    5
)

print("🎯 Selected:", selected)


# ============================================================
# 9️⃣0️⃣ WEIGHTED CONTENT RECOMMENDATION
# ============================================================

content = [
    "🔥 Trending",
    "⭐ Popular",
    "🆕 New",
    "💡 Recommended"
]

weights = [
    40,
    30,
    20,
    10
]

recommendation = random.choices(
    content,
    weights=weights,
    k=1
)[0]

print(
    "📱 Recommendation:",
    recommendation
)


# ============================================================
# 9️⃣1️⃣ RANDOM DECISION HELPER
# ============================================================

def random_coin():
    return random.choice([
        "Heads",
        "Tails"
    ])


print("🪙", random_coin())


# ============================================================
# 9️⃣2️⃣ RANDOM NUMBER FUNCTION
# ============================================================

def random_number(start, end):
    return random.randint(
        start,
        end
    )


print(
    "🎲",
    random_number(1, 100)
)


# ============================================================
# 9️⃣3️⃣ RANDOM PASSWORD FUNCTION
# ============================================================

def generate_password(length=12):

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    return "".join(
        random.choice(characters)
        for _ in range(length)
    )


print(
    "🔐",
    generate_password(16)
)


# ============================================================
# 9️⃣4️⃣ RANDOM OTP FUNCTION
# ============================================================

def generate_otp():

    return str(
        random.randint(
            100000,
            999999
        )
    )


print(
    "📱 OTP:",
    generate_otp()
)


# ============================================================
# 9️⃣5️⃣ RANDOM USER FUNCTION
# ============================================================

def generate_user():

    return {
        "id": random.randint(
            1000,
            9999
        ),
        "age": random.randint(
            18,
            60
        ),
        "score": random.randint(
            0,
            100
        )
    }


print(
    "👤 User:",
    generate_user()
)


# ============================================================
# 9️⃣6️⃣ RANDOM PASSWORD WITH REQUIRED CATEGORIES
# ============================================================

def strong_password(length=12):

    if length < 4:
        raise ValueError(
            "Password length must be >= 4"
        )

    required = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation),
    ]

    pool = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    remaining = [
        random.choice(pool)
        for _ in range(length - 4)
    ]

    password_list = (
        required +
        remaining
    )

    random.shuffle(password_list)

    return "".join(password_list)


print(
    "🔐 Strong password:",
    strong_password(16)
)


# ============================================================
# 9️⃣7️⃣ RANDOM SAMPLE DISTRIBUTION
# ============================================================

data = list(range(1, 21))

sample = random.sample(
    data,
    5
)

print(
    "📊 Sample:",
    sample
)


# ============================================================
# 9️⃣8️⃣ RANDOM SELECTION FROM DICTIONARY
# ============================================================

users = {
    1: "Alex",
    2: "John",
    3: "Sara",
    4: "Maya"
}

user_id = random.choice(
    list(users.keys())
)

print(
    "👤 Random user:",
    users[user_id]
)


# ============================================================
# 9️⃣9️⃣ RANDOM SELECTION FROM SET
# ============================================================

numbers = {
    10,
    20,
    30,
    40,
    50
}

selected = random.choice(
    tuple(numbers)
)

print(
    "🎯 Random set value:",
    selected
)


# ============================================================
# 🔟0️⃣ COMPLETE MINI DEMO
# ============================================================

print("\n")
print("======================================")
print("🎲 RANDOM LIBRARY MINI DEMO")
print("======================================")

# Random integer
number = random.randint(1, 100)

# Random float
decimal = random.uniform(1, 100)

# Random item
item = random.choice([
    "Python",
    "JavaScript",
    "Java",
    "C++"
])

# Random sample
sample = random.sample(
    range(1, 21),
    5
)

# Random probability
event = random.random() < 0.25

print("🔢 Number    :", number)
print("📐 Float     :", decimal)
print("🎯 Choice    :", item)
print("📊 Sample    :", sample)
print("🎲 25% Event :", event)


# ============================================================
# 🧠 RANDOM LIBRARY CHEAT SHEET
# ============================================================

"""
🐍 PYTHON random MODULE
=======================

📌 BASIC RANDOM
---------------
random.random()
    → float: [0.0, 1.0)

random.uniform(a, b)
    → random float between a and b


📌 INTEGER
----------
random.randint(a, b)
    → BOTH endpoints included

random.randrange(start, stop)
    → stop excluded

random.randrange(start, stop, step)
    → step support


📌 SELECTION
------------
random.choice(sequence)
    → one random item

random.choices(sequence, k=n)
    → multiple selections
    → duplicates possible

random.choices(
    sequence,
    weights=[...],
    k=n
)
    → weighted selection

random.sample(sequence, k)
    → unique selections

random.sample(
    population,
    counts=[...],
    k=n
)
    → sampling with repeated elements represented by counts


📌 SHUFFLING
------------
random.shuffle(list)
    → changes list IN PLACE


📌 BITS
-------
random.getrandbits(k)
    → k random bits


📌 SEED
-------
random.seed(value)
    → predictable/reproducible sequence

random.seed()
    → system-based seeding


📌 STATE
--------
random.getstate()
    → save generator state

random.setstate(state)
    → restore generator state


📌 DISTRIBUTIONS
----------------
random.uniform()

random.triangular()

random.normalvariate()

random.lognormvariate()

random.expovariate()

random.vonmisesvariate()

random.gammavariate()

random.betavariate()

random.paretovariate()

random.weibullvariate()

random.gauss()


📌 PRACTICAL
------------
🎲 Dice
🪙 Coin
🎟️ Lottery
🔐 Password
📱 OTP
🏆 Winner
👥 Team selection
🃏 Card deck
🎮 Game randomness
🧪 A/B testing
🚩 Feature flags
📊 Simulation


⚠️ IMPORTANT
------------

1️⃣ randint(a, b)
   → b INCLUDED

2️⃣ randrange(a, b)
   → b EXCLUDED

3️⃣ choice()
   → one item

4️⃣ choices()
   → multiple items,
     duplicates possible

5️⃣ sample()
   → unique selections

6️⃣ shuffle()
   → original list changes

7️⃣ random.seed()
   → useful for testing/simulation

8️⃣ random module is NOT meant for
   cryptographic security.

9️⃣ For security-sensitive values
   use Python's secrets module.

🔟 random.random()
   → [0.0, 1.0)


🚀 CORE FLOW

                🎲 random
                    │
       ┌────────────┼────────────┐
       ↓            ↓            ↓
   🔢 Numbers    🎯 Choice    🔀 Shuffle
       │            │            │
 randint()      choice()      shuffle()
 randrange()    choices()     sample()
 uniform()                     │
                               ↓
                         🧪 Simulation
                               │
                    ┌──────────┼──────────┐
                    ↓          ↓          ↓
                  🎮 Game    📊 Data    🧪 Testing
"""