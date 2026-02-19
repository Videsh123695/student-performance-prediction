import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("data/student_performance.csv")

# Set style
sns.set(style="whitegrid")

# 1. Distribution of Final Score
plt.figure(figsize=(6,4))
sns.histplot(df["final_score"], kde=True)
plt.title("Distribution of Final Score")
plt.show()

# 2. Study Hours vs Final Score
plt.figure(figsize=(6,4))
sns.scatterplot(x="hours_studied", y="final_score", data=df)
plt.title("Study Hours vs Final Score")
plt.show()

# 3. Attendance vs Final Score
plt.figure(figsize=(6,4))
sns.scatterplot(x="attendance", y="final_score", data=df)
plt.title("Attendance vs Final Score")
plt.show()

# 4. Correlation Heatmap
plt.figure(figsize=(7,5))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Feature Correlation Heatmap")
plt.show()
