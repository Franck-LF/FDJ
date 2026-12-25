import numpy as np
import streamlit as st

from utils.ui import render_section_heading


def _toggle_number_selection(selection_key: str, number: int) -> None:
    selected_numbers = set(st.session_state.get(selection_key, []))
    if number in selected_numbers:
        selected_numbers.remove(number)
    elif len(selected_numbers) < 5:
        selected_numbers.add(number)
    st.session_state[selection_key] = sorted(selected_numbers)


def _clear_number_selection(selection_key: str) -> None:
    st.session_state[selection_key] = []


def _select_bonus_number(bonus_key: str, number: int) -> None:
    st.session_state[bonus_key] = number


@st.fragment
def render_tab_simulator(game: str) -> None:
    """Permet de composer un tirage et en affiche les statistiques.

    Args:
        game: Nom du jeu utilisé pour créer des clés de widgets uniques.
    """
    render_section_heading("Composer un tirage")
    selection_key = f"{game.lower()}_simulator_selected_numbers"
    selected_numbers = st.session_state.setdefault(selection_key, [])

    selection_info, bonus_column = st.columns([4, 1], gap="medium")
    with selection_info:
        # st.caption(
        #     f"{len(selected_numbers)} / 5 numéros sélectionnés "
        #     "— clique sur une boule pour l'ajouter ou la retirer."
        # )
        with st.container(key=f"{game.lower()}_simulator_number_grid"):
            for row_start in range(1, 50, 7):
                number_columns = st.columns(7, gap="small")
                for column, number in zip(
                    number_columns,
                    range(row_start, min(row_start + 7, 50)),
                ):
                    with column:
                        st.button(
                            str(number),
                            key=f"{game.lower()}_simulator_number_{number}",
                            type=(
                                "primary"
                                if number in selected_numbers
                                else "secondary"
                            ),
                            disabled=(
                                number not in selected_numbers
                                and len(selected_numbers) == 5
                            ),
                            width="stretch",
                            on_click=_toggle_number_selection,
                            args=(selection_key, number),
                        )
    bonus_key = f"{game.lower()}_simulator_bonus"
    bonus_number = st.session_state.setdefault(bonus_key, 1)
    with bonus_column:
        # st.caption("Numéro bonus")
        with st.container(key=f"{game.lower()}_simulator_bonus_grid"):
            for row_start in range(1, 11, 2):
                bonus_columns = st.columns(2, gap="small")
                for column, number in zip(
                    bonus_columns,
                    range(row_start, row_start + 2),
                ):
                    with column:
                        st.button(
                            str(number),
                            key=(
                                f"{game.lower()}_simulator_bonus_number_"
                                f"{number}"
                            ),
                            type=(
                                "primary"
                                if number == bonus_number
                                else "secondary"
                            ),
                            width="stretch",
                            on_click=_select_bonus_number,
                            args=(bonus_key, number),
                        )

    st.button(
        "Effacer la sélection",
        key=f"{game.lower()}_simulator_clear",
        disabled=not selected_numbers,
        on_click=_clear_number_selection,
        args=(selection_key,),
    )

    if len(selected_numbers) != 5:
        st.info(
            "Sélectionne cinq numéros principaux pour afficher les statistiques."
        )
        return

    numbers = sorted(selected_numbers)
    numbers_array = np.asarray(numbers, dtype=np.int64)
    modulo_signature_cards = []
    for modulo in range(2, 11):
        modulo_counts = np.bincount(
            numbers_array % modulo,
            minlength=modulo,
        )
        modulo_signature = "-".join(map(str, modulo_counts))
        modulo_signature_cards.append(
            '<div class="modulo-signature-card">'
            f'<span class="modulo-signature-rank">Modulo {modulo}</span>'
            f'<strong class="modulo-signature-value">{modulo_signature}</strong>'
            f'<span class="modulo-signature-count">'
            f'Restes 0 à {modulo - 1}</span>'
            "</div>"
        )
    modulo_signature_cards = "".join(modulo_signature_cards)

    statistics = [
        ("Somme", str(int(numbers_array.sum())), "blue"),
        ("Moyenne", f"{numbers_array.mean():.2f}", "green"),
        ("Médiane", f"{np.median(numbers_array):.2f}", "violet"),
        ("Écart-type", f"{numbers_array.std(ddof=0):.2f}", "gold"),
        ("Minimum", str(int(numbers_array.min())), "blue"),
        ("Maximum", str(int(numbers_array.max())), "green"),
        ("Étendue", str(int(numbers_array.max() - numbers_array.min())), "violet"),
    ]
    statistic_cards = "".join(
        (
            f'<div class="simulator-stat-card simulator-stat-card--{color}">'
            f'<span class="simulator-stat-label">{label}</span>'
            f'<strong class="simulator-stat-value">{value}</strong>'
            "</div>"
        )
        for label, value, color in statistics
    )

    render_section_heading("Statistiques du tirage simulé")
    with st.container(
        border=True,
        key=f"{game.lower()}_simulator_statistics",
    ):
        st.markdown(
            f"**Numéros :** {' – '.join(map(str, numbers))} "
            f"**| Bonus :** {bonus_number}"
        )
        st.markdown(
            f'<div class="simulator-stat-cards">{statistic_cards}</div>',
            unsafe_allow_html=True,
        )

        st.markdown(
            '<section class="modulo-signature-summary">'
            '<h4>Signatures modulo</h4>'
            '<div class="modulo-signature-cards">'
            f"{modulo_signature_cards}"
            "</div></section>",
            unsafe_allow_html=True,
        )