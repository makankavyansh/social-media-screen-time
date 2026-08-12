import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

st.set_page_config(
    page_title="Mental Health & Social Media Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Mental Health & Social Media Analytics Dashboard")
st.write("Interactive analysis of social media usage, screen time, sleep, anxiety, wellbeing and related factors.")

@st.cache_data
def load_data():
    excel_path = "EXCEL QUERIES.xlsx"
    csv_path = "mental_health_dataset.csv"

    if os.path.exists(excel_path):
        df = pd.read_excel(excel_path, sheet_name="cleaned data of project")
    elif os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
    else:
        raise FileNotFoundError("EXCEL QUERIES.xlsx or mental_health_dataset.csv was not found")

    df.columns = (
        df.columns.str.strip().str.lower().str.replace(" ", "_")
    )
    df = df.drop_duplicates()
    df = df.replace(["", " ", "NA", "N/A", "null", "NULL"], pd.NA)

    numeric_columns = [
        "age", "platforms_used_count", "daily_screen_hours",
        "daily_notifications", "minutes_to_first_check_after_waking",
        "avg_sleep_hours", "anxiety_score_0to27", "low_mood_score_0to27",
        "life_satisfaction_1to10", "loneliness_1to10", "self_esteem_1to10",
        "fomo_1to10", "social_comparison_1to10",
        "physical_activity_days_per_week"
    ]

    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            df[col] = df[col].fillna(df[col].median())

    categorical_columns = [
        "gender", "occupation", "region", "most_used_platform",
        "night_time_use", "primary_purpose", "uses_screen_time_limits",
        "attempted_digital_detox", "seeks_mental_health_support",
        "wellbeing_band"
    ]

    for col in categorical_columns:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip().str.title()
            if not df[col].mode().empty:
                df[col] = df[col].fillna(df[col].mode()[0])

    if "age" in df.columns:
        df["age"] = df["age"].clip(10, 100)
    if "daily_screen_hours" in df.columns:
        df["daily_screen_hours"] = df["daily_screen_hours"].clip(0, 24)
    if "daily_notifications" in df.columns:
        df["daily_notifications"] = df["daily_notifications"].clip(lower=0)
    if "avg_sleep_hours" in df.columns:
        df["avg_sleep_hours"] = df["avg_sleep_hours"].clip(0, 24)

    for col in ["anxiety_score_0to27", "low_mood_score_0to27"]:
        if col in df.columns:
            df[col] = df[col].clip(0, 27)

    for col in [
        "life_satisfaction_1to10", "loneliness_1to10",
        "self_esteem_1to10", "fomo_1to10", "social_comparison_1to10"
    ]:
        if col in df.columns:
            df[col] = df[col].clip(1, 10)

    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error("EXCEL QUERIES.xlsx (sheet: cleaned data of project) or mental_health_dataset.csv was not found. Place the project files in the same folder as app.py.")
    st.stop()

st.sidebar.header("🔎 Filters")
filtered_df = df.copy()

if "gender" in df.columns:
    options = sorted(df["gender"].dropna().unique().tolist())
    selected = st.sidebar.multiselect("Gender", options, default=options)
    filtered_df = filtered_df[filtered_df["gender"].isin(selected)]

if "occupation" in df.columns:
    options = sorted(df["occupation"].dropna().unique().tolist())
    selected = st.sidebar.multiselect("Occupation", options, default=options)
    filtered_df = filtered_df[filtered_df["occupation"].isin(selected)]

if "region" in df.columns:
    options = sorted(df["region"].dropna().unique().tolist())
    selected = st.sidebar.multiselect("Region", options, default=options)
    filtered_df = filtered_df[filtered_df["region"].isin(selected)]

if "most_used_platform" in df.columns:
    options = sorted(df["most_used_platform"].dropna().unique().tolist())
    selected = st.sidebar.multiselect("Most Used Platform", options, default=options)
    filtered_df = filtered_df[filtered_df["most_used_platform"].isin(selected)]

st.subheader("📌 Key Performance Indicators")
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Total Participants", f"{len(filtered_df):,}")
with c2:
    st.metric("Average Age", f"{filtered_df['age'].mean():.1f}")
with c3:
    st.metric("Avg Screen Time", f"{filtered_df['daily_screen_hours'].mean():.2f} hrs")
with c4:
    st.metric("Avg Sleep", f"{filtered_df['avg_sleep_hours'].mean():.2f} hrs")

c5, c6, c7, c8 = st.columns(4)

with c5:
    st.metric("Avg Anxiety Score", f"{filtered_df['anxiety_score_0to27'].mean():.2f}")
with c6:
    st.metric("Life Satisfaction", f"{filtered_df['life_satisfaction_1to10'].mean():.2f}/10")
with c7:
    st.metric("Average FOMO", f"{filtered_df['fomo_1to10'].mean():.2f}/10")
with c8:
    st.metric("Average Loneliness", f"{filtered_df['loneliness_1to10'].mean():.2f}/10")

st.divider()

def show_bar(series, title, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(x=series.values, y=series.index, ax=ax)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    st.pyplot(fig)
    plt.close(fig)

st.subheader("⏱️ Average Screen Time by Occupation")
occupation_screen = filtered_df.groupby("occupation")["daily_screen_hours"].mean().sort_values()
show_bar(occupation_screen, "Average Screen Time by Occupation", "Average Screen Hours", "Occupation")

c1, c2 = st.columns(2)

with c1:
    st.subheader("😟 Average Anxiety by Gender")
    data = filtered_df.groupby("gender")["anxiety_score_0to27"].mean().reset_index()
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.barplot(data=data, x="gender", y="anxiety_score_0to27", ax=ax)
    ax.set_title("Average Anxiety Score by Gender")
    st.pyplot(fig)
    plt.close(fig)

with c2:
    st.subheader("📱 Screen Time Distribution")
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.histplot(filtered_df["daily_screen_hours"], bins=20, kde=True, ax=ax)
    ax.set_title("Distribution of Daily Screen Time")
    ax.set_xlabel("Daily Screen Hours")
    st.pyplot(fig)
    plt.close(fig)

st.subheader("📈 Screen Time vs Anxiety")
fig, ax = plt.subplots(figsize=(9, 5))
sns.scatterplot(data=filtered_df, x="daily_screen_hours", y="anxiety_score_0to27", hue="gender", ax=ax)
ax.set_title("Relationship Between Screen Time and Anxiety")
st.pyplot(fig)
plt.close(fig)

c1, c2 = st.columns(2)

with c1:
    st.subheader("😴 Screen Time vs Sleep")
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.regplot(data=filtered_df, x="daily_screen_hours", y="avg_sleep_hours", ax=ax)
    ax.set_title("Screen Time vs Average Sleep Hours")
    st.pyplot(fig)
    plt.close(fig)

with c2:
    st.subheader("🛌 Sleep Hours by Gender")
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.boxplot(data=filtered_df, x="gender", y="avg_sleep_hours", ax=ax)
    ax.set_title("Sleep Hours by Gender")
    st.pyplot(fig)
    plt.close(fig)

st.subheader("📱 Most Used Social Media Platforms")
platform_count = filtered_df["most_used_platform"].value_counts()
show_bar(platform_count, "Social Media Platform Usage", "Number of Participants", "Platform")

st.subheader("🌍 Average Screen Time by Region")
region_screen = filtered_df.groupby("region")["daily_screen_hours"].mean().sort_values()
show_bar(region_screen, "Average Screen Time by Region", "Average Screen Hours", "Region")

c1, c2 = st.columns(2)

with c1:
    st.subheader("🧠 Screen Time by Wellbeing Band")
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.boxplot(data=filtered_df, x="wellbeing_band", y="daily_screen_hours", ax=ax)
    ax.set_title("Daily Screen Time by Wellbeing Band")
    ax.tick_params(axis="x", rotation=20)
    st.pyplot(fig)
    plt.close(fig)

with c2:
    st.subheader("🔔 Notifications vs Anxiety")
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.scatterplot(data=filtered_df, x="daily_notifications", y="anxiety_score_0to27", hue="gender", ax=ax)
    ax.set_title("Daily Notifications vs Anxiety")
    st.pyplot(fig)
    plt.close(fig)

st.subheader("😴 Average Sleep Hours by Occupation")
sleep = filtered_df.groupby("occupation")["avg_sleep_hours"].mean().sort_values()
show_bar(sleep, "Average Sleep Hours by Occupation", "Average Sleep Hours", "Occupation")

st.subheader("👥 Age vs Average Screen Time")
age_screen = filtered_df.groupby("age")["daily_screen_hours"].mean()
fig, ax = plt.subplots(figsize=(10, 5))
sns.lineplot(x=age_screen.index, y=age_screen.values, marker="o", ax=ax)
ax.set_xlabel("Age")
ax.set_ylabel("Average Screen Hours")
ax.set_title("Age vs Average Screen Time")
st.pyplot(fig)
plt.close(fig)

st.subheader("👤 Gender Distribution")
gender_count = filtered_df["gender"].value_counts()
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(gender_count.values, labels=gender_count.index, autopct="%1.1f%%", startangle=90)
ax.set_title("Gender Distribution")
st.pyplot(fig)
plt.close(fig)

st.subheader("🧘 Digital Detox Attempts")
detox = filtered_df["attempted_digital_detox"].value_counts()
show_bar(detox, "Digital Detox Attempts", "Number of Participants", "Status")

st.divider()
st.subheader("📋 Filtered Dataset")
st.dataframe(filtered_df, use_container_width=True)

csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download Filtered Data",
    data=csv,
    file_name="filtered_mental_health_dataset.csv",
    mime="text/csv"
)

st.divider()
st.caption("Mental Health & Social Media Analytics Project | Python • Pandas • NumPy • Matplotlib • Seaborn • Streamlit")
