from dataclasses import dataclass, field
import pandas as pd
import streamlit as st
import config

DATE_KEY = "filter_date"
BRAND_KEY = "filter_brand"
MAP_KEY = "map_chart"


@dataclass
class Filters:
    start: pd.Timestamp
    end: pd.Timestamp
    # Column name -> selected values. An empty list means "no filter".
    selections: dict[str, list[str]] = field(default_factory=dict)

    @property
    def period_days(self) -> int:
        return int((self.end - self.start).days) + 1

    def previous_period(self) -> "Filters":
        """Same filters, shifted to the period of equal length just before."""
        length = self.end - self.start + pd.Timedelta(1, unit="D")
        return Filters(self.start - length, self.end - length, self.selections)


def apply_filters(df: pd.DataFrame, filters: Filters) -> pd.DataFrame:
    mask = df["date"].between(filters.start, filters.end)
    for column, values in filters.selections.items():
        if values:
            mask &= df[column].isin(values)
    return df[mask]




def filter_key(column: str) -> str:
    return f"filter_{column}"


# --- State -------------------------------------------------------------------
def _defaults(df: pd.DataFrame) -> dict:
    defaults = {
        DATE_KEY: (df["date"].min().date(), df["date"].max().date()),
        BRAND_KEY: list(config.BRAND_ORDER),
    }
    defaults.update({filter_key(c): [] for c in config.FILTER_DIMENSIONS})
    return defaults


def init_state(df: pd.DataFrame) -> None:
    """Give every filter its default value the first time the page loads."""
    for key, value in _defaults(df).items():
        st.session_state.setdefault(key, value)


def reset_filters(df: pd.DataFrame) -> None:
    """Button callback: put every filter back to its default."""
    st.session_state.update(_defaults(df))


# --- Filter bar --------------------------------------------------------------
def _dimension_options(df: pd.DataFrame, column: str) -> list[str]:
    """Options of a dimension filter; countries are narrowed to the chosen continents."""
    source = df
    if column == "country" and st.session_state.get(filter_key("continent")):
        source = df[df["continent"].isin(st.session_state[filter_key("continent")])]
    options = sorted(source[column].unique())
    # A selected value that is no longer an option would make Streamlit raise an error.
    key = filter_key(column)
    st.session_state[key] = [v for v in st.session_state.get(key, []) if v in options]
    return options


def filter_bar(df: pd.DataFrame) -> Filters:
    """Draw the filters (two rows of four) and return the current filter state."""
    with st.container(border=True):
        row1 = st.columns([1.4, 1.4, 1, 1])
        row2 = st.columns([1, 1, 1, 0.6], vertical_alignment="bottom")

        row1[0].date_input("Period", key=DATE_KEY, format="DD.MM.YYYY",
                           min_value=df["date"].min().date(), max_value=df["date"].max().date())
        row1[1].pills("Brand", config.BRAND_ORDER, selection_mode="multi", key=BRAND_KEY)

        dimension_slots = [row1[2], row1[3], row2[0], row2[1], row2[2]]
        for slot, (column, label) in zip(dimension_slots, config.FILTER_DIMENSIONS.items()):
            slot.multiselect(label, _dimension_options(df, column),
                             key=filter_key(column), placeholder="All")

        row2[3].button("Reset filters", on_click=reset_filters, args=(df,),
                       width="stretch")

    return _current_filters(df)


def _current_filters(df: pd.DataFrame) -> Filters:
    dates = st.session_state[DATE_KEY]
    start = dates[0] if len(dates) > 0 else df["date"].min()
    end = dates[1] if len(dates) > 1 else start       # while the user is picking the 2nd date
    selections = {c: st.session_state[filter_key(c)] for c in config.FILTER_DIMENSIONS}
    # No brand selected means "no brand", not "all brands".
    selections["brand"] = st.session_state[BRAND_KEY] or ["__none__"]
    return Filters(pd.Timestamp(start), pd.Timestamp(end), selections)