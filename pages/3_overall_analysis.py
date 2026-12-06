import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.title("🗺️ Overall India Analysis")

st.subheader("Explore India's Census Data")

df=pd.read_csv("india.csv")

fig1= px.scatter(df, x="Population",y="Literate",size= "Male_Literate",color= "Female_Literate",hover_data="District",hover_name= "State",
                    title= "Population vs Literacy Analysis",size_max=40,color_continuous_scale="Turbo")


st.sidebar.subheader("📐 Population vs Literacy Analysis")
plot = st.sidebar.button("Plot👍👍")
if plot:
    st.plotly_chart(fig1, use_container_width=True)


st.subheader("District Analysis")
state_list = df["State"].unique()
selected_state = st.sidebar.selectbox("Select State as primary parameter", state_list)
state_df = df[df["State"]==selected_state]

column=df.columns
com=["State","District"]
updated_com = column.drop(com)
secondary = st.sidebar.selectbox("select secondary paramerter",updated_com)

# KPI CARDS

total_population = state_df["Population"].sum()

total_literate = state_df["Literate"].sum()

literacy_rate = (total_literate / total_population) * 100

total_districts = state_df["District"].nunique()


# Create 4 columns

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Population 👥",
        value=f"{total_population:,.0f}"
    )

with col2:
    st.metric(
        label="Total Literate Population 📚",
        value=f"{total_literate:,.0f}"
    )

with col3:
    st.metric(
        label="Literacy Rate 📊",
        value=f"{literacy_rate:.2f}%"
    )

with col4:
    st.metric(
        label="Total Districts 📍",
        value=total_districts
    )
fig2 = px.bar(state_df, x="District",y=secondary,color= "Literacy_rate",hover_name="District",color_continuous_scale="Turbo")
plot2 = st.sidebar.button("plot Bar Chart 📊")
if plot2:
    st.plotly_chart(fig2 , use_container_width=True)
plot3 = st.sidebar.button(" Plot Pie Chart 🥧")
if plot3:
    st.plotly_chart(px.pie(state_df, names="District",
                           values=secondary,
                           color= "Literacy_rate",
                           hover_name="District",
                           color_discrete_sequence=px.colors.qualitative.Bold),
                    use_container_width=True)

if st.button("⬅️ Previous"):
    st.switch_page("pages/4_state_wise.py")