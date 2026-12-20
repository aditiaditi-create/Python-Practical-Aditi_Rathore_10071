# Name: Aditi Rathore
# Roll Number: 10071
# Unit: 5
# Question Number: 5.2 - Multi-Chart Student Performance Report
import matplotlib
matplotlib.use("Agg")           # works without a display; remove if you want plt.show()
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

np.random.seed(42)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 24
df = pd.DataFrame({"Student": [f"Student_{i:02d}" for i in range(1, n + 1)]})
for sub in subjects:
    df[sub] = np.random.randint(35, 100, n)

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    if p >= 80: return "A"
    if p >= 70: return "B"
    if p >= 60: return "C"
    if p >= 50: return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
print(df.round(2).to_string(index=False))

averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
print("\nSubject averages:\n", averages.round(2))
print("\nGrade distribution:\n", grade_counts)

# (a) Grouped / coloured bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]
bars = ax.bar(averages.index, averages.values, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}",
            ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig("bar_chart.png", dpi=300)
plt.close(fig)

# (b) Pie chart with exploded top slice
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.12 if g == grade_counts.idxmax() else 0 for g in grade_counts.index]
wedges, texts, autotexts = ax.pie(
    grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%", explode=explode,
    startangle=90, shadow=True,
    colors=["#2ecc71", "#3498db", "#f1c40f", "#e67e22", "#e74c3c"][:len(grade_counts)])
ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
ax.legend(wedges, [f"Grade {g}" for g in grade_counts.index], title="Grades",
          loc="center left", bbox_to_anchor=(1, 0.5))
fig.tight_layout()
fig.savefig("pie_chart.png", dpi=300)
plt.close(fig)

# (c) Histogram of overall percentages
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--",
           label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(True, linestyle=":", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig("histogram.png", dpi=300)
plt.close(fig)

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
