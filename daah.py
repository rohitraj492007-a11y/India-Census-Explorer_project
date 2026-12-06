import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title = "India Census Dashboard",
    layout = "wide",
    page_icon = "in"
)


home = st.Page(
    "pages/1_India_overview.py",
    title="India Overview",
    default=True
)

analysis1= st.Page(
    "pages/2_analysis.py",
    title="Map Analysis"
)

analysis2= st.Page(
    "pages/3_overall_analysis.py",
    title="Overall Analysis"
)

analysis3 = st.Page(
    "pages/4_state_wise.py",
    title="State Analysis"
)


pg = st.navigation([home, analysis1,analysis2,analysis3])

pg.run()











