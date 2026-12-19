
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load the student dataset
df = pd.read_csv("python/student_performance.csv")

# Create folder for saving charts
os.makedirs("visualization/charts", exist_ok=True)

# Display dataset information
print("STUDENT PERFORMANCE DATA")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nAverage Scores:")
print(df[["Math_Score", "English_Score", "Science_Score"]].mean())

# Set chart style
sns.set_style("whitegrid")

# 1. Bar Chart: Average Scores
average_scores = df[["Math_Score", "English_Score", "Science_Score"]].mean()

plt.figure(figsize=(8, 5))
average_scores.plot(kind="bar")
plt.title("Average Student Scores by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("visualization/charts/average_scores.png")
plt.show()

# 2. Pie Chart: Gender Distribution
plt.figure(figsize=(6, 6))
df["Gender"].value_counts().plot(
    kind="pie", autopct="%1.1f%%"
)
plt.title("Student Gender Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualization/charts/gender_distribution.png")
plt.show()

# 3. Histogram: Study Hours
plt.figure(figsize=(8, 5))
plt.hist(df["Study_Hours"], bins=5, edgecolor="black")
plt.title("Distribution of Student Study Hours")
plt.xlabel("Study Hours")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("visualization/charts/study_hours.png")
plt.show()

# 4. Box Plot: Subject Scores
plt.figure(figsize=(8, 5))
sns.boxplot(data=df[["Math_Score", "English_Score", "Science_Score"]])
plt.title("Comparison of Student Scores")
plt.xlabel("Subjects")
plt.ylabel("Scores")
plt.tight_layout()
plt.savefig("visualization/charts/score_comparison.png")
plt.show()

print("\nAll charts have been generated successfully!")
