
import pandas as pd
import plotly.express as px
import streamlit as st

from calculations.loto.constants import COLUMNS_N
from utils.ui import (
    render_interval_result,
    render_section_heading,
    render_summary_cards,
)


def render_tab_std(game, df):
    """Affiche la distribution et l'évolution de l'écart-type des tirages.

    L'écart-type de population (``ddof=0``) est calculé pour les cinq numéros
    principaux de chaque tirage. L'onglet présente les statistiques, les
    intervalles, un filtre, un graphique chronologique et l'historique enrichi.

    Args:
        game: Nom du jeu affiché dans le titre du graphique chronologique.
        df: Historique contenant une colonne ``date`` et les colonnes N1 à N5.
    """

    # Calcul de l'écart-type des cinq numéros principaux de chaque tirage.
    draw_std = df[COLUMNS_N].std(axis=1, ddof=0)
    draws_with_analysis = df.copy()
    draws_with_analysis["ecart_type"] = draw_std
    draw_dates = pd.to_datetime(df["date"])

    render_section_heading("Distribution des écarts-types")
    # Histogramme de la distribution des écarts-types.
    histogram = px.histogram(
        x=draw_std,
        nbins=20,
        labels={"x": "Écart-type", "count": "Nombre de tirages"},
    )
    histogram.update_layout(
        margin={"l": 20, "r": 20, "t": 20, "b": 20},
    )
    st.plotly_chart(
        histogram,
        width="stretch",
        config={"displayModeBar": False},
    )

    # Résumé statistique avec les dates des valeurs extrêmes.
    min_std = float(draw_std.min())
    max_std = float(draw_std.max())
    min_dates = ", ".join(
        draw_dates[draw_std == min_std].dt.strftime("%d/%m/%Y")
    )
    max_dates = ", ".join(
        draw_dates[draw_std == max_std].dt.strftime("%d/%m/%Y")
    )

    render_section_heading("Résumé des écarts-types")
    with st.container(border=True):
        render_summary_cards(
            [
                ("Écart-type minimal", f"{min_std:.2f}", min_dates, "min"),
                ("Écart-type maximal", f"{max_std:.2f}", max_dates, "max"),
                (
                    "Écart-type moyen",
                    f"{draw_std.mean():.2f}",
                    None,
                    "mean",
                ),
            ]
        )

    # Intervalles centraux selon plusieurs niveaux de couverture.
    interval_rows = []
    for percentage in range(90, 0, -10):
        tail_probability = (100 - percentage) / 200
        lower_bound = draw_std.quantile(
            tail_probability,
            interpolation="nearest",
        )
        upper_bound = draw_std.quantile(
            1 - tail_probability,
            interpolation="nearest",
        )
        interval_rows.append(
            {
                "Couverture": f"{percentage} %",
                "Intervalle des écarts-types": (
                    f"{lower_bound:.2f} – {upper_bound:.2f}"
                ),
            }
        )

    render_section_heading("Intervalles symétriques")
    st.dataframe(
        pd.DataFrame(interval_rows),
        hide_index=True,
        width="stretch",
    )

    # Part des tirages dont l'écart-type appartient à l'intervalle choisi.
    render_section_heading("Filtrer par intervalle d'écart-type")
    with st.container(border=True):
        slider_column, result_column = st.columns(
            [3, 2],
            gap="medium",
            vertical_alignment="center",
        )
        if min_std == max_std:
            selected_interval = (min_std, max_std)
            with slider_column:
                st.caption("Tous les tirages ont le même écart-type.")
        else:
            with slider_column:
                selected_interval = st.slider(
                    "Intervalle des écarts-types",
                    min_value=min_std,
                    max_value=max_std,
                    value=(min_std, max_std),
                    step=0.01,
                    format="%.2f",
                    key=f"{game.lower()}_std_interval",
                )

        draws_in_interval = draw_std.between(
            selected_interval[0],
            selected_interval[1],
            inclusive="both",
        ).sum()
        percentage_in_interval = draws_in_interval / len(draw_std) * 100
        with result_column:
            render_interval_result(
                percentage_in_interval,
                draws_in_interval,
                len(draw_std),
            )

    # Préparation de la courbe chronologique et des numéros dans l'infobulle.
    std_by_draw = df[["date", *COLUMNS_N]].copy()
    std_by_draw["Écart-type"] = draw_std
    std_by_draw["date"] = draw_dates
    std_by_draw = std_by_draw.sort_values("date")

    render_section_heading(f"Écart-type de chaque tirage — {game}")
    # Évolution chronologique de l'écart-type.
    fig = px.line(
        std_by_draw,
        x="date",
        y="Écart-type",
        markers=True,
        hover_data=COLUMNS_N,
        labels={"date": "Date", "Écart-type": "Écart-type du tirage"},
    )
    fig.update_traces(line={"color": "#1769aa", "width": 2}, marker={"size": 1})
    fig.update_layout(
        hovermode="closest",
        margin={"l": 20, "r": 20, "t": 20, "b": 20},
    )
    st.plotly_chart(
        fig,
        width="stretch",
        config={"displayModeBar": False},
    )

    # Historique complet enrichi de la colonne calculée.
    render_section_heading("Historique des tirages")
    st.dataframe(
        draws_with_analysis.iloc[::-1],
        hide_index=True,
        width="stretch",
    )
