import pandas as pd
import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt

st.title("🎓 Campus Insights Dashboard")

# Load and prepare data
df = pd.read_csv("data/student.csv")
subjects = ["Math", "Science", "English", "History"]
df["Total Marks"] = df[subjects].sum(axis=1)
df["Average Marks"] = df[subjects].mean(axis=1)

# Optional branch filter
branch_filter = st.selectbox("Filter by Branch:", ["All"] + list(df["Branch"].unique()))
if branch_filter != "All":
    df = df[df["Branch"] == branch_filter]

# Average marks by year
st.subheader("📊 Average Marks by Year")
avg_by_year = df.groupby("Year")["Average Marks"].mean()
st.bar_chart(avg_by_year)

# Top 5 performers
st.subheader("🏅 Top Performers")
top = df.sort_values(by="Average Marks", ascending=False).head(5)[["Name", "Average Marks"]]
st.dataframe(top)
