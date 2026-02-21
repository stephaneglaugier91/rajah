from rajah.aggregation_functions import AggregationFunction

import pandas as pd


def aggregate_columns(
    df: pd.DataFrame, group_by: str | list[str], agg_map: dict[str, AggregationFunction]
) -> pd.DataFrame:
    def apply_aggs(group):
        return pd.Series(
            {col: agg_func(group, col) for col, agg_func in agg_map.items()}
        )

    return df.groupby(group_by).apply(apply_aggs).reset_index()


def build_tree(
    df: pd.DataFrame, group_by: str | list[str], agg_map: dict[str, AggregationFunction]
) -> dict[tuple[str, ...], pd.DataFrame]:
    if isinstance(group_by, str):
        group_by = [group_by]

    tree = {}
    for i in range(1, len(group_by) + 1):
        gb = group_by[:i]
        tree[tuple(gb)] = aggregate_columns(df, group_by=gb, agg_map=agg_map)
    return tree
