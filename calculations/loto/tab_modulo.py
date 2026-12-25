from html import escape

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

from calculations.loto.constants import COLUMNS_N
from utils.ui import render_section_heading


@st.cache_data(show_spinner=False)
def _calculate_modulo_data(
    df: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return draw signatures and mean class counts for modulo 2 to 10."""
    draws_with_signatures = df.copy()
    values = draws_with_signatures[COLUMNS_N].to_numpy(dtype=np.int64)
    class_mean_rows = []

    for modulo in range(2, 11):
        remainders = values % modulo
        counts = np.stack(
            [
                (remainders == remainder).sum(axis=1)
                for remainder in range(modulo)
            ],
            axis=1,
        )
        class_mean_rows.extend(
            {
                "Modulo": modulo,
                "Classe": remainder,
                "Moyenne par tirage": counts[:, remainder].mean(),
            }
            for remainder in range(modulo)
        )
        draws_with_signatures[f"MOD_{modulo}"] = [
            "-".join(map(str, row)) for row in counts
        ]

    return draws_with_signatures, pd.DataFrame(class_mean_rows)


def render_tab_modulo(game: str, df: pd.DataFrame) -> None:
    """Affiche les signatures de répartition des restes modulo 2 à 10.

    Args:
        game: Nom du jeu utilisé dans les identifiants des graphiques.
        df: Draw history containing columns N1 to N5.
    """

    if df.empty:
        st.warning("Aucun tirage à analyser.")
        return

    # Calcule les signatures une seule fois et réutilise le résultat au rerun.
    draws_with_signatures, class_means = _calculate_modulo_data(df)

    # Moyenne du nombre de numéros dans chaque classe de reste.
    render_section_heading("Moyenne d'apparition des classes modulo 2 à 10")
    st.caption(
        "Moyenne du nombre de numéros principaux dans chaque classe, "
        "par tirage sélectionné."
    )
    chart_rows = ((2, 3, 4, 5), (6, 7, 8), (9, 10))
    for row_modulos in chart_rows:
        columns = st.columns(len(row_modulos), gap="small")
        for column, m in zip(columns, row_modulos):
            with column:
                mean_by_class = class_means[class_means["Modulo"] == m]
                mean_chart = px.bar(
                    mean_by_class,
                    x="Classe",
                    y="Moyenne par tirage",
                    text_auto=".2f",
                    title=f"Modulo {m}",
                    labels={
                        "Classe": "Classe",
                        "Moyenne par tirage": "Moyenne / tirage",
                    },
                )
                mean_chart.update_layout(
                    height=300,
                    margin={"l": 20, "r": 12, "t": 40, "b": 20},
                )
                st.plotly_chart(
                    mean_chart,
                    width="stretch",
                    config={"displayModeBar": False},
                    key=f"{game.lower()}_modulo_{m}_class_mean",
                )

    # Affiche successivement les études des signatures modulo 2 à 10.
    for m in range(2, 11):
        signature_column = f"MOD_{m}"
        signature_frequencies = (
            draws_with_signatures[signature_column]
            .value_counts()
            .rename_axis("Signature")
            .rename("Nombre de tirages")
            .reset_index()
        )

        # Affiche toutes les répartitions paires/impaires modulo 2.
        if m == 2:
            signature_frequencies = (
                signature_frequencies.set_index("Signature")
                .reindex(
                    [f"{even}-{5 - even}" for even in range(5, -1, -1)],
                    fill_value=0,
                )
                .rename_axis("Signature")
                .reset_index()
            )

        render_section_heading(f"Fréquence des signatures modulo {m}")

        signature_limit = 2 if m == 2 else 5 if m == 3 else m
        top_signatures = (
            signature_frequencies[
                signature_frequencies["Nombre de tirages"] > 0
            ]
            .sort_values(
                ["Nombre de tirages", "Signature"],
                ascending=[False, True],
                kind="stable",
            )
            .head(signature_limit)
        )
        signature_cards = "".join(
            (
                '<div class="modulo-signature-card">'
                f'<span class="modulo-signature-rank">#{rank}</span>'
                f'<strong class="modulo-signature-value">'
                f'{escape(row["Signature"])}</strong>'
                f'<span class="modulo-signature-count">'
                f'{row["Nombre de tirages"]} tirages</span>'
                "</div>"
            )
            for rank, (_, row) in enumerate(top_signatures.iterrows(), start=1)
        )
        st.markdown(
            '<section class="modulo-signature-summary">'
            '<h4>Signatures les plus fréquentes</h4>'
            f'<div class="modulo-signature-cards">{signature_cards}</div>'
            "</section>",
            unsafe_allow_html=True,
        )

        bar_chart = px.bar(
            signature_frequencies,
            x="Signature",
            y="Nombre de tirages",
            labels={
                "Signature": (
                    "Nombre de numéros pairs - impairs"
                    if m == 2
                    else f"Nombre de tirages pour chaque signature modulo {m}"
                ),
                "Nombre de tirages": "Nombre de tirages",
            },
        )
        bar_chart.update_layout(
            margin={"l": 20, "r": 20, "t": 20, "b": 20},
        )
        st.plotly_chart(
            bar_chart,
            width="stretch",
            config={"displayModeBar": False},
            key=f"{game.lower()}_modulo_{m}_signature_bar",
        )

    with st.expander("Historique complet des tirages avec signatures"):
        st.dataframe(
            draws_with_signatures.iloc[::-1],
            hide_index=True,
            width="stretch",
        )
