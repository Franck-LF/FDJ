
import os
import math
import datetime
import numpy as np
import pandas as pd
import streamlit as st
from pathlib import Path

pd.set_option('display.max_rows', 10)
pd.set_option('display.max_columns', 25)



# -----------------------------------------------------------------------------
#
#   Application layout
#
# -----------------------------------------------------------------------------


st.set_page_config(initial_sidebar_state="expanded")

style_path = Path(__file__).parent / ".streamlit" / "assets" / "style.css"
st.markdown(f"<style>{style_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

chart_values = [10, 20, 15, 30, 25]

with st.sidebar:
    st.title("En bref")
    st.caption("Résumé des données affichées")
    st.metric("Points affichés", len(chart_values))
    st.metric("Dernière valeur", chart_values[-1])

st.markdown(
    """
    <header class="hero-banner">
        <div class="hero-content">
            <span class="hero-eyebrow">TABLEAU DE BORD</span>
            <h1>Vos données, en un coup d’œil</h1>
            <p>Suivez l’évolution de vos indicateurs simplement.</p>
        </div>
        <div class="hero-mark" aria-hidden="true">↗</div>
    </header>
    """,
    unsafe_allow_html=True,
)

st.line_chart({"valeur": chart_values})






# -----------------------------------------------------------------------------
#
#   Application layout
#
# -----------------------------------------------------------------------------


@st.cache_data
def load_data():
    df = pd.read_csv('data/loto_full.csv')
    return df



columns_N = [f'N{i}' for i in range(1, 6)]
columns_B = ['B1']
columns = ['numero_de_tirage', 'date'] + columns_N + columns_B

df_loto = load_data()[columns]

st.write(df_loto)