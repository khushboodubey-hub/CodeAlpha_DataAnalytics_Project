# NOTE : to see the output, run command on terminal.(streamlit run app.py) 

import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(page_title="Job Scraping Dashboard", layout="wide")

# Title
st.title("📊 Job Listings Dashboard")
st.markdown("Web Scraped Job Data using Python & BeautifulSoup")

# Load data
df = pd.read_csv("job_data.csv")

# Sidebar filters
st.sidebar.header("🔍 Filter Jobs")

location_filter = st.sidebar.selectbox(
    "Select Location",
    options=["All"] + sorted(df["Location"].unique().tolist())
)

company_filter = st.sidebar.selectbox(
    "Select Company",
    options=["All"] + sorted(df["Company"].unique().tolist())
)

# Apply filters
filtered_df = df.copy()

if location_filter != "All":
    filtered_df = filtered_df[filtered_df["Location"] == location_filter]

if company_filter != "All":
    filtered_df = filtered_df[filtered_df["Company"] == company_filter]

# Metrics
st.subheader("📈 Key Metrics")
col1, col2, col3 = st.columns(3)

col1.metric("Total Jobs", len(filtered_df))
col2.metric("Companies", filtered_df["Company"].nunique())
col3.metric("Locations", filtered_df["Location"].nunique())

# Data table
st.subheader("📋 Job Listings")
st.dataframe(filtered_df, use_container_width=True)

# Download option
st.download_button(
    label="⬇ Download Filtered Data",
    data=filtered_df.to_csv(index=False),
    file_name="filtered_job_data.csv",
    mime="text/csv"
)
