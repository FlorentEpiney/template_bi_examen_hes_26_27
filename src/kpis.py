from dataclasses import dataclass
from typing import Callable
import pandas as pd
import config
import streamlit as st

@dataclass(frozen=True)
class Kpi:
    label: str
    compute: Callable[[pd.DataFrame], float]
    format: Callable[[float], str]
    higher_is_better: bool = True


KPIS = [
    Kpi("Revenue", lambda d: d["amount"].sum(), config.compact),
    Kpi("Reservations", len, config.integer),
    Kpi("Avg booking value", lambda d: d["amount"].mean(), config.decimal),
    Kpi("Rooms booked", lambda d: d["nb_rooms"].sum(), config.integer),
    Kpi("Room-service revenue", lambda d: d["room_services"].sum(), config.compact),
    Kpi("Avg member discount", lambda d: d["member_discount"].mean(), config.decimal,
        higher_is_better=False),
]


@dataclass(frozen=True)
class KpiResult:
    label: str
    value: str
    change_pct: float | None      # vs previous period, None if not comparable
    is_good: bool | None          # None when there is no change to judge


def evaluate(current: pd.DataFrame, previous: pd.DataFrame) -> list[KpiResult]:
    results = []
    for kpi in KPIS:
        now = kpi.compute(current)
        before = kpi.compute(previous) if len(previous) else None
        change = config.percent_change(now, before)
        is_good = None if change is None else (change >= 0) == kpi.higher_is_better
        results.append(KpiResult(kpi.label, kpi.format(now), change, is_good))
    return results


def kpi_row(current: pd.DataFrame, previous: pd.DataFrame) -> None:
    results = evaluate(current, previous)
    for column, kpi, result in zip(st.columns(len(results)), KPIS, results):
        if result.change_pct is None:
            # Same wording as the Dash version, shown under the value.
            column.metric(result.label, result.value, border=True,
                          delta="no previous period to compare", delta_color="off",
                          delta_arrow="off")
            continue
        column.metric(
            result.label, result.value, border=True,
            delta=f"{abs(result.change_pct):,.1f}%",
            delta_arrow="up" if result.change_pct >= 0 else "down",
            delta_color="green" if result.is_good else "red",
            delta_description="vs previous period",
        )