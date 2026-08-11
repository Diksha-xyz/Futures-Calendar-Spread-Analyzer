import plotly.graph_objects as go
from plotly.subplots import make_subplots


def price_comparison_chart(df):
    """Plot near-month and far-month futures prices."""
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["Near_Month"],
            mode="lines",
            name="Near Month",
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["Far_Month"],
            mode="lines",
            name="Far Month",
        )
    )

    fig.update_layout(
        title="Near-Month vs Far-Month Futures",
        xaxis_title="Date",
        yaxis_title="Price",
        hovermode="x unified",
    )

    return fig


def spread_chart(df):
    """Plot the calendar spread and its rolling mean."""
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["Calendar_Spread"],
            mode="lines",
            name="Calendar Spread",
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["Spread_Mean"],
            mode="lines",
            name="20-Day Mean",
        )
    )

    fig.update_layout(
        title="Calendar Spread",
        xaxis_title="Date",
        yaxis_title="Far Month - Near Month",
        hovermode="x unified",
    )

    return fig


def zscore_chart(df, threshold=2):
    """Plot the spread Z-score with ±threshold reference levels."""
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=df["Spread_ZScore"],
            mode="lines",
            name="Z-Score",
        )
    )

    fig.add_hline(
        y=threshold,
        line_dash="dash",
        annotation_text=f"+{threshold}",
    )

    fig.add_hline(
        y=-threshold,
        line_dash="dash",
        annotation_text=f"-{threshold}",
    )

    fig.add_hline(y=0, line_dash="dot")

    fig.update_layout(
        title="Calendar Spread Z-Score",
        xaxis_title="Date",
        yaxis_title="Z-Score",
        hovermode="x unified",
    )

    return fig
