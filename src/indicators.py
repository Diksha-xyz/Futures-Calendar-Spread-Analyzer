import pandas as pd


def calculate_indicators(df, window=20):
    """Calculate basic statistical indicators for the spread."""
    result = df.copy()

    result["Spread_Change"] = result["Calendar_Spread"].diff()

    result["Spread_Volatility"] = (
        result["Spread_Change"]
        .rolling(window=window)
        .std()
    )

    result["Near_Month_Return"] = (
        result["Near_Month"].pct_change() * 100
    )

    result["Far_Month_Return"] = (
        result["Far_Month"].pct_change() * 100
    )

    return result
