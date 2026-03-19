"""Helper functions for Plotly visualizations.

This module provides utility functions to simplify adding traces and setting layouts
"""

import plotly.graph_objects as go
from numpy.typing import ArrayLike


def plot(
    fig: go.Figure,
    x: ArrayLike,
    y: ArrayLike,
    *,
    name: str,
    size: int = 3,
    row: int = 1,
    col: int = 1,
    secondary_y: bool = False,
    dashed: bool = False,
    use_gl: bool = True,
    shape: str | None = None,
) -> go.Figure:
    """
    Add a line trace to an existing Plotly figure.

    Args:
        fig: Plotly Figure to modify.
        x: X‑axis array.
        y: Y‑axis array.
        name: Label for the trace.
        size: Line width.
        row: Row index in subplot grid.
        col: Column index in subplot grid.
        secondary_y: Whether to plot on the secondary y-axis.
        dashed: Whether to use a dashed line.
        use_gl: Use Scattergl (WebGL) for faster rendering.
        shape: Line shape (e.g. "linear", "spline", "hv", etc.).

    Returns:
        The figure with the added trace.

    """
    trace_cls = go.Scattergl if use_gl else go.Scatter
    fig.add_trace(
        trace_cls(
            x=x,
            y=y,
            name=name,
            mode="lines",
            line=dict(width=size, dash="dash" if dashed else None),
            line_shape=shape,
        ),
        row=row,
        col=col,
        secondary_y=secondary_y,
    )
    return fig


def set_layout(
    fig: go.Figure,
    x_titles: list[str] | None = None,  # row-major order
    y_titles: list[str] | None = None,  # row-major order
    *,
    font_size: int = 20,
    sz: int = 20,
    cr: str = "#000000",
    showlegend: bool = True,
) -> go.Figure:
    """
    Apply per-subplot axis titles + styling to ANY (rows x cols) subplot grid.

    x_titles and y_titles should be lists in row-major order.

    Example for 2x2 grid:
        x_titles = ["t1", "t2", "t3", "t4"]
        y_titles = ["y1", "y2", "y3", "y4"]
    """
    layout_dict = fig.to_dict().get("layout")

    # Count unique x and y axes by checking layout keys
    xaxis_count = len([key for key in layout_dict if key.startswith("xaxis")])
    yaxis_count = len([key for key in layout_dict if key.startswith("yaxis")])

    fig.update_layout(
        font_size=font_size,
        legend=dict(font=dict(size=sz, color=cr)),
        title_font=dict(size=sz, color=cr),
        showlegend=showlegend,
    )

    # Loop through all subplot cells (row-major)
    idx = 0
    for r in range(1, yaxis_count + 1):
        xt = x_titles[idx] if x_titles and idx < len(x_titles) else None
        yt = y_titles[idx] if y_titles and idx < len(y_titles) else None

        fig.update_xaxes(
            row=r,
            col=1,
            title_text=xt,
            title_font=dict(size=sz, color=cr) if xt else None,
            tickfont=dict(size=sz, color=cr),
            showgrid=True,
            gridcolor="rgba(150,150,150,0.25)",
            zeroline=False,
        )

        fig.update_yaxes(
            row=r,
            col=1,
            title_text=yt,
            title_font=dict(size=sz, color=cr) if yt else None,
            tickfont=dict(size=sz, color=cr),
            showgrid=True,
            gridcolor="rgba(150,150,150,0.25)",
            zeroline=False,
        )

        idx += 1

    return fig
