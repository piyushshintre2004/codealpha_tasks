import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import PercentFormatter
from scipy.stats import chi2_contingency
age_df = pd.read_csv("EDA_Titanic/train.csv")
age_df["AgeGroup"] = pd.cut(
    age_df["Age"],
    bins=[0, 12, 18, 35, 60, 100],
    labels=["Child", "Teenager", "Adult", "Middle Age", "Senior"]
)
df = pd.read_csv("EDA_Titanic/train.csv")
# Research Questions:
# 1. Does gender affect survival?
# 2. Does passenger class affect survival?
# 3. Does age affect survival?
# 4. Does ticket fare relate to survival?
# 5. What is the overall survival rate?
print(df.head())
print("Dataset Shape:", df.shape)
print("Column Names:", df.columns)
print("\nDataset Information:")
df.info()
print("\nMissing Values:")
print(df.isnull().sum())
print("\nSurvival Count:")
print(df["Survived"].value_counts())
print("\nSurvival Percentage:")
print(df["Survived"].value_counts(normalize=True) * 100)
print("\nSurvival by Gender:")
print(pd.crosstab(df["Sex"], df["Survived"]))
print("\nSurvival Rate by Gender:")
print(df.groupby("Sex")["Survived"].mean() * 100)
print("\nSurvival by Passenger Class:")
print(pd.crosstab(df["Pclass"], df["Survived"]))
print("\nSurvival Rate by Passenger Class:")
print(df.groupby("Pclass")["Survived"].mean() * 100)
print("\nAverage Age of Survivors and Non-Survivors:")
print(df.groupby("Survived")["Age"].mean())
df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[0, 12, 18, 35, 60, 100],
    labels=["Child", "Teenager", "Adult", "Middle Age", "Senior"]
)
print("\nSurvival Rate by Age Group:")
print(df.groupby("AgeGroup", observed=False)["Survived"].mean() * 100)
print("\nAverage Fare of Survivors and Non-Survivors:")
print(df.groupby("Survived")["Fare"].mean())
print("\nOverall Survival Rate:")
print(df["Survived"].mean() * 100)

print("\nMedian Age:")
print(df["Age"].median())
df["Age"] = df["Age"].fillna(df["Age"].median())

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[0, 12, 18, 35, 60, 100],
    labels=["Child", "Teenager", "Adult", "Middle Age", "Senior"]
)
print("\nMissing Values After Final Cleaning:")
print(df.isnull().sum())
print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nChi-Square Test: Gender vs Survival")
contingency_table = pd.crosstab(df["Sex"], df["Survived"])
chi2, p_value, dof, expected = chi2_contingency(contingency_table)
print("Chi-Square Statistic:", chi2)
print("P-Value:", p_value)
print("\nChi-Square Test: Passenger Class vs Survival")

contingency_table = pd.crosstab(df["Pclass"], df["Survived"])
chi2, p_value, dof, expected = chi2_contingency(contingency_table)
print("Chi-Square Statistic:", chi2)
print("P-Value:", p_value)

plt.figure(figsize=(7, 5))
sns.barplot(
    data=df,
    x="Sex",
    y="Survived"
)
plt.title("Survival Rate by Gender")
plt.xlabel("Gender")
plt.ylabel("Survival Rate")
plt.gca().yaxis.set_major_formatter(PercentFormatter(1.0))
plt.savefig("EDA_Titanic/gender_survival.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(7, 5))
sns.barplot(
    data=df,
    x="Pclass",
    y="Survived"
)
plt.title("Survival Rate by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate")
plt.gca().yaxis.set_major_formatter(PercentFormatter(1.0))
plt.savefig("EDA_Titanic/class_survival.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(8, 5))
sns.barplot(
   data=age_df,
    x="AgeGroup",
    y="Survived"
)
plt.title("Survival Rate by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Survival Rate")
plt.gca().yaxis.set_major_formatter(PercentFormatter(1.0))
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("EDA_Titanic/agegroup_survival.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(7, 5))
sns.barplot(
    data=df,
    x="Survived",
    y="Fare"
)
plt.title("Average Fare by Survival Status")
plt.xlabel("Survival Status (0 = No, 1 = Yes)")
plt.ylabel("Average Fare")
plt.xticks([0, 1], ["Not Survived", "Survived"])
plt.tight_layout()
plt.savefig("EDA_Titanic/fare_survival.png", dpi=300, bbox_inches="tight")
plt.show()

df.to_csv("EDA_Titanic/cleaned_titanic.csv", index=False)
print("\nCleaned Dataset Saved Successfully!")