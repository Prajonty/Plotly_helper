"""Hi I am a nightmare."""

import numpy as np
from plotly import subplots
from helper import plotly_helper as ph

if __name__ == "__main__":
    a: np.ndarray = np.linspace(1, 10, 100)
    aa: np.ndarray = np.power(a, 2)
    aaa: np.ndarray = np.power(a, 10)

    fig = subplots.make_subplots(rows=3, cols=1, shared_xaxes=True)
    ph.plot(fig, a, a, name="a - power 1", row=1, col=1)
    ph.plot(fig, a, aa, name="a - power 2", row=2, col=1)
    ph.plot(fig, a, aaa, name="a - power 3", row=3, col=1)
    ph.set_layout(fig, x_titles=["a", "a", "a"], y_titles=["a^1", "a^2", "a^3"])
    fig.show()
