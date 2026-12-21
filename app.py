
import pandas as pd
import streamlit as st

pd.set_option('display.max_rows', 10)
pd.set_option('display.max_columns', 25)

st.set_page_config(initial_sidebar_state="expanded")

pg = st.navigation(
    [
        st.Page("pages/1_Loto.py", title="Loto"),
        st.Page("pages/2_Euromillions.py", title="Euromillions"),
    ]
)
pg.run()