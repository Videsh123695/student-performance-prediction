import pandas as pd

# Load dataset
df = pd.read_csv("data/student_performance.csv")

print("Initial Data Shape:", df.shape)

# 1. Check missing values
print("\nMissing Values:\n", df.isnull().sum())

# 2. Check duplicates
print("\nDuplicate Rows:", df.duplicated().sum())

# 3. Data types
print("\nData Types:\n", df.dtypes)

# 4. Basic statistics
print("\nStatistical Summary:\n", df.describe())
