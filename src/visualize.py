import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set(style="whitegrid")
plt.figure(figsize=(10, 6))

# 1. Branch-wise Average Marks Bar Chart
branch_avg = pd.read_csv("outputs/branch_average_marks.csv")

plt.figure(figsize=(8, 5))
sns.barplot(data=branch_avg, x="Branch", y="Average Marks", palette="viridis")
plt.title("📊 Branch-wise Average Marks")
plt.ylabel("Average Marks")
plt.xlabel("Branch")
plt.tight_layout()
plt.savefig("outputs/branch_avg_plot.png")
plt.close()

# 2. Top Performers - Horizontal Bar Chart
top = pd.read_csv("outputs/top_performers.csv")
top = top.sort_values(by="Average Marks")  # for horizontal plot

plt.figure(figsize=(8, 6))
sns.barplot(data=top, x="Average Marks", y="Name", palette="coolwarm")
plt.title("🏅 Top 10 Performers")
plt.xlabel("Average Marks")
plt.ylabel("Student Name")
plt.tight_layout()
plt.savefig("outputs/top_performers_plot.png")
plt.close()

# 3. Placement Status Pie Chart
placements = pd.read_csv("data/placement.csv")
placed_counts = placements["Placed"].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(placed_counts, labels=placed_counts.index, autopct="%1.1f%%", startangle=140, colors=["#4CAF50", "#FF5252"])
plt.title("🎓 Placement Status Distribution")
plt.tight_layout()
plt.savefig("outputs/placement_pie.png")
plt.close()

print("✅ All visualizations saved in outputs/")
