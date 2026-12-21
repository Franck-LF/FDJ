import pandas as pd
import streamlit as st

from utils.ui import render_shared_layout


st.set_page_config(initial_sidebar_state="expanded")

df = pd.DataFrame(
    {
        "date": pd.date_range("2026-01-02", periods=10, freq="7D"),
        "N1": [3, 7, 1, 6, 9, 2, 5, 8, 4, 10],
        "N2": [12, 14, 18, 17, 21, 16, 19, 23, 20, 25],
        "N3": [24, 27, 29, 31, 33, 30, 34, 36, 38, 39],
        "N4": [35, 38, 37, 40, 42, 41, 43, 45, 46, 47],
        "N5": [48, 49, 50, 44, 49, 50, 48, 50, 49, 50],
        "E1": [2, 4, 6, 8, 1, 3, 5, 7, 9, 11],
        "E2": [9, 10, 12, 11, 7, 8, 10, 12, 11, 12],
    }
)
nb_draws = df.shape[0]
selected_draws = render_shared_layout(nb_draws, game="euromillions")


# -----------------------------------------------------------------------------
#
# Calculus
#
# -----------------------------------------------------------------------------

tab_frequency, tab_sum_mean_std, tab3 = st.tabs([
    "Fréquences",
    "Statistiques",
    "Analyses"
])


# ---------------------------
# Frequency of number
# ---------------------------
with tab_frequency:
    pass

# ---------------------------
# Sum, Mean, Std
# ---------------------------
with tab_sum_mean_std:
    pass


# ---------------------------
# 
# ---------------------------
with tab3:
    pass


st.caption("Données fictives de démonstration — à remplacer par le vrai fichier.")
st.write(df.tail(selected_draws).iloc[::-1])