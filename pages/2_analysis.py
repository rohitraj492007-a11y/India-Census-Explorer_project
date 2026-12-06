import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


st.title("🗺️ India Census Map Analysis")
st.subheader("Explore India's Demographic Distribution")

df=pd.read_csv("india.csv")
list_of_state= list(df["State"].unique())
list_of_state.insert(0,"Overall India")

st.sidebar.title("📌 Visualization of India")

selected_state = st.sidebar.selectbox("Select a State",list_of_state)

list= df.columns
primary= st.sidebar.selectbox("select primary parameter",list)
secondary = st.sidebar.selectbox("select secondary paramerter",list)

plot = st.sidebar.button("Plot Graph👍")


if plot:
    st.text("📍size represents primary parameter")
    st.text("📍color represents seconday parameter")
    if selected_state == "Overall India":
        fig = px.scatter_map(df, lat="Latitude", lon="Longitude"
                             , zoom=4,size=primary,color=secondary,size_max=35,height=850,
                             map_style="carto-positron",hover_name = "District",
                                color_continuous_scale="Plasma")
        st.plotly_chart(fig,use_container_width= True)

    else:
        state_df = df[df["State"]==selected_state]
        fig = px.scatter_map(state_df, lat="Latitude", lon="Longitude"
                             , zoom=4, size=primary, color=secondary, size_max=35, height=800,
                             map_style="carto-positron",hover_name = "District", color_continuous_scale="Plasma")
        st.plotly_chart(fig, use_container_width=True)


if st.button("Next ➡️"):
    st.switch_page("pages/3_Overall_Analysis.py")