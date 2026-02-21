from typing import Any, Protocol

import pandas as pd


class AggregationFunction(Protocol):
    def __call__(self, df: pd.DataFrame, target_col: str) -> Any: ...


def no_agg(df: pd.DataFrame, target_col: str) -> Any:
    if len(df) == 1:
        return df[target_col].iloc[0]
    return None


def unique_values(df: pd.DataFrame, target_col: str) -> str:
    unique_values = df[target_col].unique()
    return ",".join(map(str, unique_values))


def sum_values(df: pd.DataFrame, target_col: str) -> float:
    return df[target_col].sum()


class WeightedAverage:
    def __init__(self, weight_col: str):
        self.weight_col = weight_col

    def __call__(self, df: pd.DataFrame, target_col: str) -> float:
        weighted_sum = (df[target_col] * df[self.weight_col]).sum()
        total_weight = df[self.weight_col].sum()
        return weighted_sum / total_weight if total_weight != 0 else 0.0


class SumWeightIf:
    def __init__(self, weight_col: str, value: Any):
        self.weight_col = weight_col
        self.value = value

    def __call__(self, df: pd.DataFrame, target_col: str) -> float:
        filtered_df = df[df[target_col] == self.value]
        return filtered_df[self.weight_col].sum()


class WeightedSum:
    def __init__(self, weight_col: str):
        self.weight_col = weight_col

    def __call__(self, df: pd.DataFrame, target_col: str) -> float:
        return (df[target_col] * df[self.weight_col]).sum()