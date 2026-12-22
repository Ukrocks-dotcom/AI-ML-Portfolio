"""Optional charts from committed JSON reports (install matplotlib)."""
import json
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parent
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False,
    "axes.spines.right": False, "axes.titleweight": "bold", "axes.labelcolor": "#243b53",
    "axes.edgecolor": "#a0aec0", "xtick.color": "#334e68", "ytick.color": "#334e68",
    "figure.facecolor": "#ffffff", "axes.facecolor": "#ffffff",
})
colors = ["#3268a8", "#14927b"]
def read(name):
    return json.loads((root / name / "results.json").read_text())
def finish(fig, name):
    fig.tight_layout()
    fig.savefig(root/name/"results.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

meter=read("meter-watch")
fig,ax=plt.subplots(figsize=(8,3.6))
x=np.arange(3)
keys=["precision","recall","f1"]
for i,(name,label) in enumerate([("absolute_residual_baseline","Residual baseline"),("isolation_forest","Isolation Forest")]):
    bars=ax.bar(x+(i-.5)*.34,[meter[name][k] for k in keys],.34,label=label,color=colors[i])
    ax.bar_label(bars,fmt="%.3f",fontsize=9,padding=2)
ax.set_xticks(x,["Precision","Recall","F1"]); ax.set_ylim(0,1.18)
ax.set_title("MeterWatch: simpler baseline ties on F1",loc="left")
ax.set_ylabel("Score"); ax.legend(frameon=False,loc="upper center",ncol=2);ax.grid(axis="y",alpha=.16)
finish(fig,"meter-watch")

retail=read("retail-forecast")
rows=retail["first_14_test_days"]
fig,ax=plt.subplots(figsize=(8,3.8))
days=[r["day"] for r in rows]
ax.plot(days,[r["actual"] for r in rows],"o-",label="Observed",color="#1e293b",linewidth=2,markersize=4)
ax.plot(days,[r["model"] for r in rows],"o-",label="Gradient boosting",color=colors[1],linewidth=2,markersize=3)
ax.plot(days,[r["naive"] for r in rows],"--",label="Seasonal naive",color=colors[0],linewidth=1.8)
ax.set_title("RetailForecast: first 14 held-out days (synthetic)",loc="left")
ax.set_xlabel("Day index");ax.set_ylabel("Demand (units)");ax.legend(frameon=False,ncol=3,fontsize=9);ax.grid(alpha=.16)
finish(fig,"retail-forecast")

vision=read("digit-vision")
rows=vision["noise_stress_test"]
fig,ax=plt.subplots(figsize=(8,3.8))
for i,(name,label) in enumerate([("standard_scale_accuracy","StandardScaler + SVC"),("fixed_scale_accuracy","Fixed pixel scale + SVC")]):
    ax.plot([r["noise_std"] for r in rows],[100*r[name] for r in rows],"o-",label=label,color=colors[i],linewidth=2)
ax.set_title("DigitVision: exploratory Gaussian noise stress test",loc="left")
ax.set_xlabel("Noise standard deviation (pixel units)");ax.set_ylabel("Accuracy (%)")
ax.set_ylim(0,110);ax.set_xticks([0,.5,1,2,4]);ax.legend(frameon=False,loc="center right");ax.grid(alpha=.16)
finish(fig,"digit-vision")
