"""The neighbourhood transaction chart counts eligible records and obeys the shared filters."""

import pandas as pd

from bh_itbi.diagnostics import neighbourhood_transactions_table
from bh_itbi.figures import neighbourhood_transactions_figure
from bh_itbi.filters import Filters, filter_transactions
from bh_itbi.text.diagnostics import TRANSACTIONS_EMPTY_MESSAGE
from bh_itbi.views.diagnostics import build_diagnostics_view


def test_table_ranks_neighbourhoods_and_drops_empty_categories() -> None:
    names = pd.Series(
        ["B", "A", "A", "C", "A", "B"],
        dtype=pd.CategoricalDtype(["A", "B", "C", "UNUSED"]),
    )
    table = neighbourhood_transactions_table(pd.DataFrame({"neighbourhood": names}), top=2)
    assert table["neighbourhood"].tolist() == ["A", "B"]
    assert table["n"].tolist() == [3, 2]


def test_figure_lists_the_largest_neighbourhood_first_from_the_top() -> None:
    table = pd.DataFrame({"neighbourhood": ["SAVASSI", "CENTRO"], "n": [30, 10]})
    figure = neighbourhood_transactions_figure(table)
    # Horizontal bars are drawn bottom-up, so the last category is shown at the top.
    assert list(figure.data[0].y) == ["Centro", "Savassi"]
    assert list(figure.data[0].x) == [10, 30]


def test_empty_table_shows_the_empty_message() -> None:
    figure = neighbourhood_transactions_figure(
        neighbourhood_transactions_table(
            pd.DataFrame({"neighbourhood": pd.Series([], dtype="string")})
        )
    )
    assert figure.layout.annotations[0].text == TRANSACTIONS_EMPTY_MESSAGE


def test_counts_follow_the_filters_chosen_at_the_top(snapshot_frame: pd.DataFrame) -> None:
    whole = Filters()
    one_year = Filters(start_year=2023, end_year=2023)
    wide = build_diagnostics_view(snapshot_frame, whole).transactions
    narrow = build_diagnostics_view(snapshot_frame, one_year).transactions

    # The chart never counts records outside the selected period.
    assert narrow["n"].sum() <= len(filter_transactions(snapshot_frame, one_year))
    assert narrow["n"].sum() < wide["n"].sum()

    # A neighbourhood filter leaves only that neighbourhood, with all of its records.
    name = str(wide["neighbourhood"].iloc[0])
    chosen = Filters(neighbourhoods=(name,))
    only = build_diagnostics_view(snapshot_frame, chosen).transactions
    assert only["neighbourhood"].astype(str).tolist() == [name]
    assert only["n"].iloc[0] == len(filter_transactions(snapshot_frame, chosen))
