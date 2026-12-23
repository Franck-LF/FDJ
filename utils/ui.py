
import base64
from html import escape
from typing import Literal, Optional, Sequence, Tuple

import streamlit as st

from utils.constants import CSS_FILE, LOGO_FILE, NB_DRAWS_DEFAULT


def render_section_heading(title: str) -> None:
    st.markdown(
        f'<h3 class="section-heading">{escape(title)}</h3>',
        unsafe_allow_html=True,
    )


def render_interval_result(
    percentage: float,
    draws_in_interval: int,
    total_draws: int,
) -> None:
    st.markdown(
        f"""
        <div class="interval-result">
            <div class="interval-result-summary">
                <span class="interval-result-label">Part des tirages</span>
                <strong class="interval-result-percentage">
                    {percentage:.1f} %
                </strong>
            </div>
            <span
                class="interval-result-count"
                aria-label="{draws_in_interval} tirages concernés sur {total_draws}"
            >
                {draws_in_interval} / {total_draws} tirages
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )


_SummaryCard = Tuple[str, str, Optional[str], Literal["min", "max", "mean"]]


def render_summary_cards(cards: Sequence[_SummaryCard]) -> None:
    rendered_cards = []
    for label, value, detail, variant in cards:
        detail_markup = (
            f'<span class="summary-card-detail" aria-label="Date du tirage">'
            f"{escape(detail)}</span>"
            if detail is not None
            else ""
        )
        rendered_cards.append(
            f'<div class="summary-card summary-card--{variant}">'
            f'<span class="summary-card-label">{escape(label)}</span>'
            f'<strong class="summary-card-value">{escape(value)}</strong>'
            f"{detail_markup}</div>"
        )

    layout_class = " summary-cards--three" if len(cards) == 3 else ""
    st.markdown(
        f'<div class="summary-cards{layout_class}">'
        f'{"".join(rendered_cards)}</div>',
        unsafe_allow_html=True,
    )


def render_shared_layout(nb_draws: int,
                         game: Literal["loto", 
                                       "euromillions", 
                                       'eurodreams', 
                                       'keno', 
                                       'crescendo']
                         ) -> int:
    '''
        Set up the display of all pages and load the sidebar
        Args:
         - nb_draws: number of draws,
         - game: name of the game,
        Return:
         Slider value (which correspond with number of draws user chose).
    '''

    # Load LOGO
    logo_data = base64.b64encode(LOGO_FILE.read_bytes()).decode("ascii")
    st.markdown(
        f"<style>{CSS_FILE.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )

    # Load Sidebar
    with st.sidebar:
        # st.title("En bref")
        # st.caption("Nombre de tirages à afficher")
        if nb_draws < 1:
            st.warning("Aucun tirage disponible.")
            selected_draws = 0
        else:
            selected_draws = st.slider(
                "Nombre de tirages",
                min_value=1,
                max_value=nb_draws,
                value=NB_DRAWS_DEFAULT,
            )
        st.metric("Tirages affichés", selected_draws)

    # Display Banner (color depends of 'game')
    st.markdown(
        f"""
        <header class="hero-banner hero-banner--{game}">
            <img class="hero-logo" src="data:image/png;base64,{logo_data}" alt="Logo FDJ">
            <div class="hero-content">
                <h1> {game.upper()}</h1>
            </div>
        </header>
        """,
        unsafe_allow_html=True,
    )

    return selected_draws
