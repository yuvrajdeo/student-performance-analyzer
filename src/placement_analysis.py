import pandas as pd

# Load placement data
df = pd.read_csv("data/placement.csv")

# Total students per branch
total_by_branch = df.groupby("Branch")["Placed"].count()

# Placed students per branch
placed_by_branch = df[df["Placed"] == "Yes"].groupby("Branch")["Placed"].count()

# Placement rate = (placed / total) * 100
placement_rate = (placed_by_branch / total_by_branch * 100).round(2).reset_index(name="Placement Rate (%)")
placement_rate.to_csv("outputs/branch_placement_rate.csv", index=False)
print("📈 Branch-wise placement rate saved to outputs/branch_placement_rate.csv")

# Average package by branch
avg_package = df[df["Placed"] == "Yes"].groupby("Branch")["Package (LPA)"].mean().round(2).reset_index()
avg_package.to_csv("outputs/average_package_by_branch.csv", index=False)
print("💰 Average package by branch saved to outputs/average_package_by_branch.csv")

# Top 10 highest packages
top_packages = df[df["Placed"] == "Yes"].sort_values(by="Package (LPA)", ascending=False).head(10)
top_packages.to_csv("outputs/top_placed_students.csv", index=False)
print("🏆 Top placed students saved to outputs/top_placed_students.csv")

# Unplaced students list
unplaced = df[df["Placed"] == "No"]
unplaced.to_csv("outputs/unplaced_students.csv", index=False)
print("❌ Unplaced students saved to outputs/unplaced_students.csv")
