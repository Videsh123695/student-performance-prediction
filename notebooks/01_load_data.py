import pandas as pd

# Load dataset
df = pd.read_csv("data/student_performance.csv")

# View data
print(df)
print("\nData Info:\n")
print(df.info())
