import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


st.title("⚖️ State Wise Analysis")

st.sidebar.subheader("📊 Visualization of State")

df=pd.read_csv("india.csv")
first=st.sidebar.selectbox("Select First State",df["State"].unique())
second = st.sidebar.selectbox("Select Second State",df["State"].unique())
p = df.columns
pk = p.drop(["State","District"])
pk = pk.append(pd.Index(["Map"]))

third = st.sidebar.selectbox("Select Third State",pk)

plot=st.sidebar.button("Plot Bar Chart 📊")
plot1= st.sidebar.button("Plot Pie Chart 🥧 ")
plot2 = st.sidebar.button("Plot Map 🗺️")


# Filter selected states
df1 = df[df["State"].isin([first, second])]

# Group by state
if third in ["Population", "Male", "Female", "Male_Literate",
          "Female_Literate", "Households_with_Internet"]:

    df2 = df1.groupby("State")[third].sum().reset_index()
    print(df2)

else:
    df2 = df1.groupby("State")[third].mean().reset_index()
    print(df2)

# Plot graph

if plot:
    st.plotly_chart(px.bar(df2,
                           x="State", y=third, color="State",
                           color_discrete_sequence=px.colors.qualitative.Bold),
                           use_container_width=True)

if plot1:
    st.plotly_chart(px.pie(df2,
                           names="State", values=third, color="State",
                           color_discrete_sequence=px.colors.qualitative.Bold),
                           use_container_width=True)






