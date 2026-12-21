
import pandas as pd
import streamlit as st
from pathlib import Path

pd.set_option('display.max_rows', 10)
pd.set_option('display.max_columns', 25)

st.set_page_config(initial_sidebar_state="expanded")

pg = st.navigation(
    [
        st.Page("pages/0_Accueil.py", title="Accueil"),
        st.Page("pages/1_Loto.py", title="Loto", default=True), 
        st.Page("pages/2_Euromillions.py", title="Euromillions"),
        st.Page("pages/3_Eurodreams.py", title="Eurodreams"),
        st.Page("pages/4_Keno.py", title="Keno"),
        st.Page("pages/5_Crescendo.py", title="Crescendo"),
    ]
)
pg.run()