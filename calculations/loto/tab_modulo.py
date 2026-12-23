
import pandas as pd
import plotly.express as px
import streamlit as st

from calculations.loto.constants import COLUMNS_N
from utils.ui import (
    render_interval_result,
    render_section_heading,
    render_summary_cards,
)


def render_tab_modulo(game, df):
    """

    Args:
        game: Game name displayed in the chart headings.
        df: DataFrame containing a ``date`` column and columns N1 to N5.
    """


    # Historique complet des tirages.
    render_section_heading("Historique des tirages")
    st.dataframe(
        df.iloc[::-1],
        hide_index=True,
        width="stretch",
    )