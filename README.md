# Plotly Helper

A Python project demonstrating Plotly subplot visualization with custom axis labeling.

## Overview

This project creates interactive plots using Plotly with multiple subplots arranged in a grid layout. It includes helper functions to simplify adding traces and styling subplot axes.

## Features

- **Multiple subplots**: Create grid layouts (rows × cols) with shared axes
- **Custom axis labels**: Apply titles to individual subplot axes in row-major order
- **WebGL rendering**: Fast rendering using Scattergl for large datasets
- **Flexible styling**: Customizable fonts, colors, grid appearance, and line styles

## Usage

```python
import numpy as np
from plotly import subplots
from helper import plotly_helper as ph

# Create data
a = np.linspace(1, 10, 100)
aa = np.power(a, 2)
aaa = np.power(a, 10)

# Create 3x1 subplot grid
fig = subplots.make_subplots(rows=3, cols=1, shared_xaxes=True)

# Add traces
ph.plot(fig, a, a, name="a - power 1", row=1, col=1)
ph.plot(fig, a, aa, name="a - power 2", row=2, col=1)
ph.plot(fig, a, aaa, name="a - power 3", row=3, col=1)

# Set axis titles and styling
ph.set_layout(fig, x_titles=["a", "a", "a"], y_titles=["a^1", "a^2", "a^3"])

fig.show()
```

## Functions

### `ph.plot(fig, x, y, name, row, col, ...)`
Add a line trace to a subplot.

### `ph.set_layout(fig, x_titles, y_titles, ...)`
Apply axis titles and styling to all subplots.
