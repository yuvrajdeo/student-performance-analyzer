import pandas as pd

print("\n🎓 Campus Insights Dashboard Summary\n")

# 1. Top performers
top_performers = pd.read_csv("outputs/top_performers.csv")
print("🏅 Top 3 Performers:")
print(top_performers[["Name", "Average Marks"]].head(3))
print()

# 2. Branch-wise average marks
branch_avg = pd.read_csv("outputs/branch_average_marks.csv")
print("📊 Branch-wise Average Marks:")
print(branch_avg)
print()

# 3. Placement stats
placements = pd.read_csv("data/placement.csv")
placed = placements[placements["Placed"] == "Yes"]
placement_rate = (len(placed) / len(placements)) * 100
avg_package = placed["Package (LPA)"].mean()

print(f"📈 Placement Rate: {placement_rate:.2f}%")
print(f"💼 Average Package: {avg_package:.2f} LPA")
print()

# 4. Top 3 Placed Students
top_placed = placed.sort_values(by="Package (LPA)", ascending=False).head(3)
print("🥇 Top 3 Packages:")
print(top_placed[["Name", "Branch", "Package (LPA)"]])
