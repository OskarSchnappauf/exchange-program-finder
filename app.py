import streamlit as st
import pandas as pd

# Load data
@st.cache_data
def load_data():
    return pd.read_csv("exchange_programs.csv")

df = load_data()

st.title("📚 Student Exchange Program Finder")
st.write("Filter available programs based on your preferences.")

# --- Sidebar Filters ---
st.sidebar.header("Filter Options")

# Continent filter
continent_list = ["All"] + sorted(df["continent"].unique().tolist())
selected_continent = st.sidebar.selectbox("Continent", continent_list)

# Europe yes/no filter
europe_only = st.sidebar.checkbox("Europe only")

# Duration range filter
min_dur, max_dur = int(df["duration_weeks"].min()), int(df["duration_weeks"].max())
duration_range = st.sidebar.slider("Duration (weeks)", min_dur, max_dur, (min_dur, max_dur))

# Language filter
language_list = ["All"] + sorted(df["language"].unique().tolist())
selected_language = st.sidebar.selectbox("Language", language_list)

# Scholarship filter
scholarship = st.sidebar.selectbox("Scholarship", ["All", "yes", "no"])

# --- Apply filters ---
filtered = df.copy()

if europe_only:
    filtered = filtered[filtered["continent"] == "Europe"]

if selected_continent != "All":
    filtered = filtered[filtered["continent"] == selected_continent]

filtered = filtered[
    (filtered["duration_weeks"] >= duration_range[0]) &
    (filtered["duration_weeks"] <= duration_range[1])
]

if selected_language != "All":
    filtered = filtered[filtered["language"] == selected_language]

if scholarship != "All":
    filtered = filtered[filtered["scholarship_available"] == scholarship]

# --- Results ---
st.subheader("Matching Programs")
st.write(f"Found **{len(filtered)}** programs.")

st.dataframe(filtered)

# Optional download button
csv = filtered.to_csv(index=False).encode('utf-8')
st.download_button("Download filtered CSV", csv, "filtered_programs.csv", "text/csv")
