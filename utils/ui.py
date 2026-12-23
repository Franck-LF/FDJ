
import base64
from html import escape
from typing import Literal

import streamlit as st

from utils.constants import CSS_FILE, LOGO_FILE, NB_DRAWS_DEFAULT


def render_section_heading(title: str) -> None:
    st.markdown(
        f'<h3 class="section-heading">{escape(title)}</h3>',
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
