
import streamlit as st

from utils.ui import render_shared_layout
from utils.data_loader import load_data_loto

st.set_page_config(initial_sidebar_state="expanded")

df = load_data_loto()
nb_draws = df.shape[0]
selected_draws = render_shared_layout(nb_draws, game="loto")

COLUMNS_N = [f'N{i}' for i in range(1, 6)]
COLUMNS_B = ['B1']
COLUMNS = ['numero_de_tirage', 'date'] + COLUMNS_N + COLUMNS_B


# Select the draws in dataframe according to slider in sidebar
draws_to_analyze = df.tail(selected_draws)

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
    number_frequencies = (
        draws_to_analyze[COLUMNS_N]
        .stack()
        .value_counts()
        .reindex(range(1, 50), fill_value=0)
        .rename_axis("Numero")
        .rename("Occurrences")
        .reset_index()
    )

    b1_frequencies = (
        draws_to_analyze["B1"]
        .value_counts()
        .reindex(range(1, 11), fill_value=0)
        .rename_axis("B1")
        .rename("Occurrences")
        .reset_index()
    )

    st.subheader("Fréquences d'apparition des numéros   ")

    # Display the frequency graphs for Numbers (N1, ... N5) and for lucky number 
    numbers_chart, b1_chart = st.columns([4, 1], gap="medium")

    with numbers_chart:
        # st.subheader("Fréquence des numéros")
        st.bar_chart(
            number_frequencies, 
            x="Numero", 
            y="Occurrences", 
            height=350
        )

    with b1_chart:
        # st.subheader("Fréquence du numéro chance")
        st.bar_chart(
            b1_frequencies,
            x="B1",
            y="Occurrences",
            horizontal=False,
            height=350,
        )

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



# Display the dataframe
st.subheader("Historique des tirages")
st.write(draws_to_analyze.iloc[::-1])
