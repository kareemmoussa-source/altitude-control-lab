"""Generate the figure from the two archived traces with Matplotlib."""
from pathlib import Path
import matplotlib.pyplot as plt
from metrics import read

fig, axes = plt.subplots(1, 3, figsize=(12, 3.75), layout="constrained")
for ax, title, xlim, ylabel in zip(axes, ["01   Climb", "02   Near the target", "03   Recorded command"],
        [(0, 2.5), (3, 10), (0, 2.5)], ["Altitude (m)", "Error (mm)", "Scope U (N)"]):
    ax.set(xlim=xlim, xlabel="Time (s)", ylabel=ylabel)
    ax.set_title(title, loc="left", weight="bold", color="#163047", pad=12)
    ax.spines[["right","top"]].set_visible(False)
    ax.grid(color="#e1e8ec")
    ax.set_axisbelow(True)
axes[0].axhline(1, color="#536478", lw=1)
axes[1].axvline(4, color="#536478", ls=":", lw=1.5)
axes[1].axhline(0, color="#536478", lw=1)
axes[1].set_ylim(-3, 11)
for case, label, style, color in [("nominal","Nominal","-","#006e76"),("negative","Negative gust","--","#bc4a15")]:
    t, y, u = read(case)
    for ax, data in zip(axes,[y,[(h-1)*1000 for h in y],u]):
        ax.plot(t,data,style,lw=2.3,color=color,label=label)
axes[1].legend(frameon=False, loc="center right",fontsize=9)
fig.savefig(Path(__file__).with_name("traces.png"),dpi=115)
