import pandas as pd


# --------------------------------------------------
# 1. LOAD DATA
# --------------------------------------------------

users = pd.read_csv("users.csv")

transactions = pd.read_csv("transactions.csv")

model_data = pd.read_csv("model_dataset.csv")


# --------------------------------------------------
# 2. VIEW FIRST ROWS
# --------------------------------------------------

print("Users:")
print(users.head())

print("\nTransactions:")
print(transactions.head())

print("\nModel Data:")
print(model_data.head())


# --------------------------------------------------
# 3. CHECK DATA SIZE
# --------------------------------------------------

print("\nDataset sizes:")

print("Users:", users.shape)

print("Transactions:", transactions.shape)

print("Model data:", model_data.shape)


# --------------------------------------------------
# 4. CHECK DATA STRUCTURE
# --------------------------------------------------

print("\nUsers information:")
users.info()

print("\nTransactions information:")
transactions.info()

print("\nModel data information:")
model_data.info()


# --------------------------------------------------
# 5. CHECK MISSING VALUES
# --------------------------------------------------

print("\nMissing values in users:")
print(users.isna().sum())

print("\nMissing values in transactions:")
print(transactions.isna().sum())

print("\nMissing values in model data:")
print(model_data.isna().sum())


# --------------------------------------------------
# 6. CHECK DUPLICATES
# --------------------------------------------------

print("\nDuplicate rows:")

print("Users:", users.duplicated().sum())

print(
    "Transactions:",
    transactions.duplicated().sum()
)

print(
    "Model data:",
    model_data.duplicated().sum()
)


# --------------------------------------------------
# 7. CONVERT DATE
# --------------------------------------------------

transactions["date"] = pd.to_datetime(
    transactions["date"]
)

print("\nDate type:")
print(transactions["date"].dtype)


# --------------------------------------------------
# 8. OCCUPATION DISTRIBUTION
# --------------------------------------------------

print("\nUsers by occupation:")

print(
    users["occupation"].value_counts()
)


# --------------------------------------------------
# 9. INCOME VS EXPENSE
# --------------------------------------------------

print("\nTransaction types:")

print(
    transactions["type"].value_counts()
)


# --------------------------------------------------
# 10. TOTAL INCOME VS EXPENSE
# --------------------------------------------------

print("\nTotal income and expenses:")

print(
    transactions.groupby("type")["amount"].sum()
)


# --------------------------------------------------
# 11. EXPENSE BY CATEGORY
# --------------------------------------------------

print("\nExpenses by category:")

expense_data = transactions[
    transactions["type"] == "expense"
]

print(
    expense_data.groupby("category")["amount"].sum()
)


# --------------------------------------------------
# 12. RISK DISTRIBUTION
# --------------------------------------------------

print("\nLiquidity risk distribution:")

print(
    model_data["liquidity_risk"].value_counts()
)


# --------------------------------------------------
# 13. AVERAGE INCOME BY OCCUPATION
# --------------------------------------------------

income_data = transactions[
    transactions["type"] == "income"
]

print("\nAverage income by occupation:")

income_by_occupation = income_data.merge(
    users,
    on="user_id",
    how="left"
)

print(
    income_by_occupation
    .groupby("occupation")["amount"]
    .mean()
)


# --------------------------------------------------
# 14. AVERAGE EXPENSE BY OCCUPATION
# --------------------------------------------------

expense_by_occupation = expense_data.merge(
    users,
    on="user_id",
    how="left"
)

print("\nAverage expense by occupation:")

print(
    expense_by_occupation
    .groupby("occupation")["amount"]
    .mean()
)


# --------------------------------------------------
# 15. MODEL DATA SUMMARY
# --------------------------------------------------

print("\nModel data summary:")

print(model_data.describe())