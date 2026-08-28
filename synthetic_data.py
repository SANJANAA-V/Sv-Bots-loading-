import random
import csv
from datetime import date, timedelta


# --------------------------------------------------
# 1. SETTINGS
# --------------------------------------------------

random.seed(42)

NUM_USERS = 100

HISTORICAL_DAYS = 180
FUTURE_DAYS = 14
TRAILING_DAYS = 30
SAFE_DAYS = 7


# --------------------------------------------------
# 2. OCCUPATIONS
# --------------------------------------------------

occupations = [
    "Delivery Rider",
    "Driver",
    "Daily Wage Worker",
    "Small Vendor",
    "Freelancer"
]


# --------------------------------------------------
# 3. GENERATE DAILY INCOME
# --------------------------------------------------

def generate_income(occupation):

    if occupation == "Delivery Rider":
        if random.random() < 0.80:
            return random.randint(500, 1200)
        return 0

    elif occupation == "Driver":
        if random.random() < 0.75:
            return random.randint(700, 1600)
        return 0

    elif occupation == "Daily Wage Worker":
        if random.random() < 0.50:
            return random.randint(500, 1000)
        return 0

    elif occupation == "Small Vendor":
        if random.random() < 0.70:
            return random.randint(500, 2500)
        return 0

    elif occupation == "Freelancer":
        if random.random() < 0.30:
            return random.randint(3000, 10000)
        return 0

    return 0


# --------------------------------------------------
# 4. GENERATE DAILY EXPENSE
# --------------------------------------------------

def generate_expense(current_date):

    # Rent on the first day of each month
    if current_date.day == 1:
        return random.randint(3000, 8000), "Rent"

    # Occasional healthcare expense
    if random.random() < 0.03:
        return random.randint(500, 3000), "Healthcare"

    # Regular food / transport expense
    if random.random() < 0.80:
        return random.randint(50, 300), random.choice(
            ["Food", "Transport"]
        )

    # No expense
    return 0, None


# --------------------------------------------------
# 5. STORAGE
# --------------------------------------------------

users = []
transactions = []


# --------------------------------------------------
# 6. GENERATE USERS + TRANSACTIONS
# --------------------------------------------------

for i in range(1, NUM_USERS + 1):

    user_id = f"U{i:03d}"

    occupation = random.choice(occupations)

    starting_balance = random.randint(3000, 15000)

    balance = starting_balance

    user = {
        "user_id": user_id,
        "occupation": occupation,
        "starting_balance": starting_balance
    }

    users.append(user)

    start_date = date(2025, 1, 1)

    total_days = HISTORICAL_DAYS + FUTURE_DAYS

    for day_number in range(total_days):

        current_date = start_date + timedelta(days=day_number)

        if day_number < HISTORICAL_DAYS:
            period = "historical"
        else:
            period = "future"

        # Income
        income = generate_income(occupation)

        if income > 0:

            balance += income

            transactions.append({
                "user_id": user_id,
                "date": current_date,
                "type": "income",
                "amount": income,
                "category": "Income",
                "period": period,
                "balance_after": round(balance, 2)
            })

        # Expense
        expense, category = generate_expense(current_date)

        if expense > 0:

            balance -= expense

            transactions.append({
                "user_id": user_id,
                "date": current_date,
                "type": "expense",
                "amount": expense,
                "category": category,
                "period": period,
                "balance_after": round(balance, 2)
            })


# --------------------------------------------------
# 7. CREATE USER-LEVEL ML DATASET
# --------------------------------------------------

model_dataset = []


for user in users:

    user_id = user["user_id"]

    user_transactions = [
        t for t in transactions
        if t["user_id"] == user_id
    ]

    historical = [
        t for t in user_transactions
        if t["period"] == "historical"
    ]

    future = [
        t for t in user_transactions
        if t["period"] == "future"
    ]

    # Historical income and expenses

    historical_income = [
        t["amount"]
        for t in historical
        if t["type"] == "income"
    ]

    historical_expenses = [
        t["amount"]
        for t in historical
        if t["type"] == "expense"
    ]

    total_income = sum(historical_income)

    total_expense = sum(historical_expenses)

    average_daily_expense = total_expense / HISTORICAL_DAYS

    # Trailing 30-day expenses

    historical_dates = sorted(
        set(t["date"] for t in historical)
    )

    last_30_dates = historical_dates[-TRAILING_DAYS:]

    trailing_30_expenses = [
        t["amount"]
        for t in historical
        if (
            t["date"] in last_30_dates
            and t["type"] == "expense"
        )
    ]

    trailing_30_total_expense = sum(trailing_30_expenses)

    trailing_30_average_expense = (
        trailing_30_total_expense / TRAILING_DAYS
    )

    # Safe balance

    safe_balance = (
        trailing_30_average_expense * SAFE_DAYS
    )

    # Current balance

    historical_transactions = sorted(
        historical,
        key=lambda x: x["date"]
    )

    current_balance = historical_transactions[-1]["balance_after"]

    # Income frequency

    income_days = len(
        set(
            t["date"]
            for t in historical
            if t["type"] == "income"
        )
    )

    income_frequency = (
        income_days / HISTORICAL_DAYS
    )

    # Income volatility

    if len(historical_income) > 1:

        income_mean = sum(historical_income) / len(
            historical_income
        )

        income_variance = sum(
            (x - income_mean) ** 2
            for x in historical_income
        ) / len(historical_income)

        income_volatility = income_variance ** 0.5

    else:
        income_volatility = 0

    # Expense volatility

    if len(historical_expenses) > 1:

        expense_mean = sum(historical_expenses) / len(
            historical_expenses
        )

        expense_variance = sum(
            (x - expense_mean) ** 2
            for x in historical_expenses
        ) / len(historical_expenses)

        expense_volatility = expense_variance ** 0.5

    else:
        expense_volatility = 0

    # Income stability score

    if income_volatility == 0:

        income_stability_score = 100

    else:

        coefficient_of_variation = (
            income_volatility /
            (sum(historical_income) / len(historical_income))
        )

        income_stability_score = max(
            0,
            min(
                100,
                100 * (1 - coefficient_of_variation)
            )
        )

    # Future 14-day risk calculation

    future_transactions = sorted(
        future,
        key=lambda x: x["date"]
    )

    risk_day = ""

    balance = current_balance

    for transaction in future_transactions:

        balance = transaction["balance_after"]

        if balance < safe_balance:

            risk_day = (
                transaction["date"] - historical_dates[-1]
            ).days

            break

    # Liquidity risk label

    if risk_day != "":
        liquidity_risk = 1
    else:
        liquidity_risk = 0

    # Store model row

    model_dataset.append({
        "user_id": user_id,
        "occupation": user["occupation"],
        "current_balance": round(current_balance, 2),
        "total_income": round(total_income, 2),
        "total_expense": round(total_expense, 2),
        "average_daily_expense": round(
            average_daily_expense, 2
        ),
        "trailing_30_average_expense": round(
            trailing_30_average_expense, 2
        ),
        "safe_balance": round(safe_balance, 2),
        "income_frequency": round(
            income_frequency, 4
        ),
        "income_volatility": round(
            income_volatility, 2
        ),
        "expense_volatility": round(
            expense_volatility, 2
        ),
        "income_stability_score": round(
            income_stability_score, 2
        ),
        "liquidity_risk": liquidity_risk,
        "risk_day": risk_day
    })


# --------------------------------------------------
# 8. SAVE USERS.CSV
# --------------------------------------------------

with open("users.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "user_id",
            "occupation",
            "starting_balance"
        ]
    )

    writer.writeheader()
    writer.writerows(users)


# --------------------------------------------------
# 9. SAVE TRANSACTIONS.CSV
# --------------------------------------------------

with open("transactions.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "user_id",
            "date",
            "type",
            "amount",
            "category",
            "period",
            "balance_after"
        ]
    )

    writer.writeheader()
    writer.writerows(transactions)


# --------------------------------------------------
# 10. SAVE MODEL DATASET
# --------------------------------------------------

with open("model_dataset.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=model_dataset[0].keys()
    )

    writer.writeheader()
    writer.writerows(model_dataset)


# --------------------------------------------------
# 11. FINAL OUTPUT
# --------------------------------------------------

print("PULSE synthetic data generation completed!")

print("Users generated:", len(users))

print("Transactions generated:", len(transactions))

print("Historical period:", HISTORICAL_DAYS, "days")

print("Future period:", FUTURE_DAYS, "days")

print("Files created:")
print("1. users.csv")
print("2. transactions.csv")
print("3. model_dataset.csv")

print("\nFirst model row:")
print(model_dataset[0])