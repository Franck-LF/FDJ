
import streamlit as st

from utils.ui import render_shared_layout
from utils.data_loader import load_data_loto
from calculations.loto.tab_frequency import render_tab_frequency
from calculations.loto.tab_sum import render_tab_sum_mean_std
from calculations.loto.tab_std import render_tab_std

st.set_page_config(initial_sidebar_state="expanded")

df = load_data_loto()
nb_draws = df.shape[0]
selected_draws = render_shared_layout(nb_draws, game="loto")

# Select the draws in dataframe according to slider in sidebar
draws_to_analyze = df.tail(selected_draws)

# -----------------------------------------------------------------------------
#
# Calculus
#
# -----------------------------------------------------------------------------

tab_frequency, tab_sum_mean_std, tab_std, tab_modulo, tab3 = st.tabs([
    "Fréquences",
    "Somme",
    "Écart-type",
    "Modulo",
    "Analyses"
])


# ---------------------------
# Frequency of number
# ---------------------------
with tab_frequency:
    render_tab_frequency('Loto', draws_to_analyze)

# ---------------------------
# Sum, Mean, Std
# ---------------------------
with tab_sum_mean_std:
    render_tab_sum_mean_std("Loto", draws_to_analyze)

# ---------------------------
# Standard deviation
# ---------------------------
with tab_std:
    render_tab_std("Loto", draws_to_analyze)

# ---------------------------
# modulo
# ---------------------------
with tab_modulo:
    render_tab_std("Loto", draws_to_analyze)

# ---------------------------
# 
# ---------------------------
with tab3:
    pass



# # Display the dataframe
# st.subheader("Historique des tirages")
# st.write(draws_to_analyze.iloc[::-1])
