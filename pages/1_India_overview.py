import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


df = pd.read_csv("india.csv")

# Display project logo
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    st.image(
        "images/India Census Explorer Sticker Badge.webp",
        use_container_width=True
    )

st.title(" IN India Census Explorer")

st.subheader("Explore India's Demographic Data")

st.write("""
An interactive platform to explore India's population,
geographical distribution and demographic information
through data visualization.
""")

st.divider()
st.subheader("India Census at a Glance ")

col1 , col2 , col3 = st.columns(3)
with col1:
    st.metric("Total States",28)

with col2:
    st.metric("Population in CR",121)

with col3:
    st.metric("Census Year","2011")

st.divider()
st.subheader("What can you Explore?")
col1 , col2 , col3 = st.columns(3)

with col1:
    st.subheader("🗺️ Geographic Analysis")
    st.write("Explore India's geographical distribution.")

with col2:
    st.subheader("📊 Population Analysis")
    st.write("Understand population-related statistics.")

with col3:
    st.subheader("📈 State Comparison")
    st.write("Compare demographic data across states.")


if st.button("Next ➡️"):
    st.switch_page("pages/2_Analysis.py")