
import pandas as pd
import streamlit as st

from calculations.loto.constants import COLUMNS_B, COLUMNS_N
from utils.ui import render_section_heading


def render_tab_frequency(game, df):
    '''
    
    '''

    number_frequencies = (
        df[COLUMNS_N]
        .stack()
        .value_counts()
        .reindex(range(1, 50), fill_value=0)
        .rename_axis("Numero")
        .rename("Occurrences")
        .reset_index()
    )

    b1_frequencies = (
        df[COLUMNS_B[0]]
        .value_counts()
        .reindex(range(1, 11), fill_value=0)
        .rename_axis(COLUMNS_B[0])
        .rename("Occurrences")
        .reset_index()
    )

    render_section_heading("Fréquences d'apparition des numéros")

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
            x=COLUMNS_B[0],
            y="Occurrences",
            horizontal=False,
            height=350,
        )

    render_section_heading("Historique des tirages")
    st.write(df.iloc[::-1])

if __name__ == '__main__':
    print("OK")