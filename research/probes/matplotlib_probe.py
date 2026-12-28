"""Probe: matplotlib behaviour across eras (offline, Agg, deterministic)."""
import os
import tempfile

os.environ.setdefault("MPLCONFIGDIR", tempfile.mkdtemp(prefix="mplconfig-"))
import matplotlib

matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib import colormaps, rcParams


def show(label, fn):
    try:
        print(label, repr(fn()))
    except Exception as exc:
        print(label, type(exc).__name__, str(exc))


# 1. rcParams defaults subset
show("rc figsize/dpi:", lambda: (rcParams["figure.figsize"], rcParams["figure.dpi"], rcParams["savefig.dpi"]))
show("rc font:", lambda: (rcParams["font.family"], rcParams["font.size"]))
show("rc prop_cycle:", lambda: [c if isinstance(c, str) else tuple(round(float(x), 4) for x in c) for c in rcParams["axes.prop_cycle"].by_key().get("color", [])[:3]])
show("rc grid/spines:", lambda: (rcParams["axes.grid"], rcParams["axes.spines.top"], rcParams["axes.spines.right"]))
# 2. line plot data + limits autoscale
fig, ax = plt.subplots()
ax.plot([0, 1, 2], [0, 1, 4])
show("autoscale:", lambda: (tuple(map(float, ax.get_xlim())), tuple(map(float, ax.get_ylim()))))
show("ticks:", lambda: ([float(x) for x in ax.get_xticks()], [float(y) for y in ax.get_yticks()]))
# 3. text metrics (font rendering drift)
text = ax.text(0, 0, "Hello drift")
fig.canvas.draw()
bbox = text.get_window_extent(renderer=fig.canvas.get_renderer())
show("text extent:", lambda: (round(float(bbox.width), 1), round(float(bbox.height), 1)))
# 4. rendered pixel summary (shape + mean, not bytes: PNG embeds version)
import numpy as np

buf = np.asarray(fig.canvas.buffer_rgba())
show("render:", lambda: (buf.shape, round(float(buf.mean()), 2), len(np.unique(buf.reshape(-1, 4), axis=0))))
plt.close(fig)
# 5. colormap + color conversion + error path
show("viridis mid:", lambda: tuple(round(float(c), 4) for c in colormaps["viridis"](0.5)))
show("to_hex:", lambda: mcolors.to_hex("tab:blue"))
show("bad color:", lambda: mcolors.to_rgba("not-a-color"))
# 6. ticker formatter + date conversion
fmt = mticker.ScalarFormatter()
fmt.set_scientific(True)
show("ticker format:", lambda: fmt.format_ticks([0.0, 1.5, 12345.0]))
show("date num:", lambda: float(mdates.date2num(mdates.datetime.datetime(2021, 1, 2, 12, 0))))
