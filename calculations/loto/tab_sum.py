
from html import escape

import pandas as pd
import plotly.express as px
import streamlit as st

from calculations.loto.constants import COLUMNS_N
from utils.ui import render_section_heading


def render_tab_sum_mean_std(game, df):
    """Display draw-sum frequencies, summary statistics, and a date chart.

    Computes the sum of columns N1 to N5 for each draw. The summary includes
    minimum and maximum sums with their dates, plus central quantile intervals
    from 90% down to 10%. A range slider reports the share of draws within a
    chosen sum interval. The line-chart hover shows the five drawn numbers, and
    the enriched draw history is displayed at the end.

    Args:
        game: Game name displayed in the chart headings.
        df: DataFrame containing a ``date`` column and columns N1 to N5.
    """

    # Calcul des sommes de chaque tirage et de leur fréquence.
    draw_sums = df[COLUMNS_N].sum(axis=1)
    draws_with_analysis = df.copy()
    draws_with_analysis["somme"] = draw_sums
    draw_dates = pd.to_datetime(df["date"])

    sum_frequencies = (
        draw_sums.value_counts()
        .sort_index()
        .rename_axis("Somme")
        .rename("Occurrences")
        .reset_index()
    )

    render_section_heading("Distribution des sommes")

    st.bar_chart(
        sum_frequencies,
        x="Somme",
        y="Occurrences",
        x_label="",
        y_label="",
        height=350,
    )

    # Calcul des sommes extrêmes, de leurs dates et des intervalles centraux.
    min_sum = int(draw_sums.min())
    max_sum = int(draw_sums.max())
    min_dates = ", ".join(
        draw_dates[draw_sums == min_sum].dt.strftime("%d/%m/%Y")
    )
    max_dates = ", ".join(
        draw_dates[draw_sums == max_sum].dt.strftime("%d/%m/%Y")
    )

    intervals = []
    for percentage in range(90, 0, -10):
        tail_probability = (100 - percentage) / 200
        lower_bound = int(
            draw_sums.quantile(tail_probability, interpolation="nearest")
        )
        upper_bound = int(
            draw_sums.quantile(1 - tail_probability, interpolation="nearest")
        )
        intervals.append((percentage, lower_bound, upper_bound))

    # Affichage du résumé et calcul de la couverture selon l'intervalle choisi.
    render_section_heading("Résumé des sommes")

    with st.container(border=True):
        st.markdown(
            f"""
            <div class="sum-extremes">
                <div class="sum-extreme-card sum-extreme-card--min">
                    <span class="sum-extreme-label">Somme minimale</span>
                    <strong class="sum-extreme-value">{min_sum}</strong>
                    <span class="sum-extreme-date" aria-label="Date du tirage">{escape(min_dates)}</span>
                </div>
                <div class="sum-extreme-card sum-extreme-card--max">
                    <span class="sum-extreme-label">Somme maximale</span>
                    <strong class="sum-extreme-value">{max_sum}</strong>
                    <span class="sum-extreme-date" aria-label="Date du tirage">{escape(max_dates)}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        interval_rows = "".join(
            (
                f"<tr><td>{intervals[index][0]} %</td>"
                f"<td>{intervals[index][1]} – {intervals[index][2]}</td>"
                + (
                    f"<td>{intervals[index + 1][0]} %</td>"
                    f"<td>{intervals[index + 1][1]} – "
                    f"{intervals[index + 1][2]}</td>"
                    if index + 1 < len(intervals)
                    else "<td></td><td></td>"
                )
                + "</tr>"
            )
            for index in range(0, len(intervals), 2)
        )
        st.markdown(
            f"""
            <div class="sum-intervals">
                <table>
                    <thead>
                        <tr>
                            <th>Couverture</th><th>Intervalle</th>
                            <th>Couverture</th><th>Intervalle</th>
                        </tr>
                    </thead>
                    <tbody>{interval_rows}</tbody>
                </table>
            </div>
            """,
            unsafe_allow_html=True,
        )

        slider_column, result_column = st.columns(
            [3, 2],
            gap="medium",
            vertical_alignment="center",
        )
        with slider_column:
            selected_interval = st.slider(
                "Intervalle des sommes",
                min_value=0,
                max_value=235,
                value=(0, 235),
                step=1,
                key=f"{game.lower()}_sum_interval",
            )
        draws_in_interval = draw_sums.between(
            selected_interval[0],
            selected_interval[1],
            inclusive="both",
        ).sum()
        percentage_in_interval = draws_in_interval / len(draw_sums) * 100
        with result_column:
            st.markdown(
                f"""
                <div class="sum-interval-result">
                    <div class="sum-interval-result-summary">
                        <span class="sum-interval-result-label">Part des tirages</span>
                        <strong class="sum-interval-result-percentage">
                            {percentage_in_interval:.1f} %
                        </strong>
                    </div>
                    <span
                        class="sum-interval-result-count"
                        aria-label="{draws_in_interval} tirages concernés sur {len(draw_sums)}"
                    >
                        {draws_in_interval} / {len(draw_sums)} tirages
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Préparation du graphique chronologique avec les numéros dans l'infobulle.
    sum_by_draw = df[["date", *COLUMNS_N]].copy()
    sum_by_draw["Somme"] = draw_sums
    sum_by_draw["date"] = draw_dates
    sum_by_draw = sum_by_draw.sort_values("date")

    render_section_heading("Somme de chaque tirage")
    fig = px.line(
        sum_by_draw,
        x="date",
        y="Somme",
        markers=True,
        hover_data=COLUMNS_N,
        labels={"date": "Date", "Somme": "Somme du tirage"},
    )
    fig.update_traces(line={"color": "#1769aa", "width": 2}, marker={"size": 1  })
    fig.update_layout(hovermode="closest", margin={"l": 20, "r": 20, "t": 20, "b": 20})
    st.plotly_chart(
        fig,
        width="stretch",
        config={"displayModeBar": False},
    )

    render_section_heading("Historique des tirages")
    st.dataframe(
        draws_with_analysis.iloc[::-1],
        hide_index=True,
        width="stretch",
    )


if __name__ == '__main__':

    df = pd.read_csv('data/loto_full.csv')
    print(render_tab_sum_mean_std('Loto', df))
