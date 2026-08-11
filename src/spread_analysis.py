import pandas as pd
import numpy as np


def calculate_spread(df):
    """
    Calculate the calendar spread between the far-month
    and near-month futures contracts.
    """
    result = df.copy()

    result["Calendar_Spread"] = (
        result["Far_Month"] - result["Near_Month"]
    )

    result["Spread_Percentage"] = (
        result["Calendar_Spread"] / result["Near_Month"]
    ) * 100

    return result


def calculate_spread_statistics(df, window=20):
    """Calculate rolling mean, standard deviation, and Z-score."""
    result = df.copy()

    result["Spread_Mean"] = (
        result["Calendar_Spread"]
        .rolling(window=window)
        .mean()
    )

    result["Spread_Std"] = (
        result["Calendar_Spread"]
        .rolling(window=window)
        .std()
    )

    result["Spread_ZScore"] = (
        (result["Calendar_Spread"] - result["Spread_Mean"])
        / result["Spread_Std"].replace(0, np.nan)
    )

    return result


def identify_extreme_spreads(df, threshold=2):
    """Label unusually wide or narrow spreads using the Z-score."""
    result = df.copy()

    result["Spread_Signal"] = "Normal"

    result.loc[
        result["Spread_ZScore"] >= threshold,
        "Spread_Signal"
    ] = "Wide"

    result.loc[
        result["Spread_ZScore"] <= -threshold,
        "Spread_Signal"
    ] = "Narrow"

    return result


def analyze_spread(df, window=20, threshold=2):
    """Run the complete spread-analysis pipeline."""
    result = calculate_spread(df)
    result = calculate_spread_statistics(result, window)
    result = identify_extreme_spreads(result, threshold)

    return result
