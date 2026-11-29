import os
import pathlib
import matplotlib
import numpy as np
import matplotlib.pyplot as plt

os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib_cache")
matplotlib.use("Agg")

output_dir = (
    pathlib.Path(__file__).resolve().parent.parent.parent
    / "Moeilijkheden"
    / "figuren-voor-oef"
)
output_dir.mkdir(parents=True, exist_ok=True)

s_waarden = [1 / 4, 1 / 3, 1 / 2, 2, 3, 4]  # s = 1 apart (rechte lijn)
t = np.linspace(0, 2 * np.pi, 400)

fig, ax = plt.subplots(figsize=(7, 7))

for s in s_waarden:
    c = 1 / (2 * np.log(s))  # middelpunt (c, 0)
    r = abs(c)  # straal
    ax.plot(c + r * np.cos(t), r * np.sin(t), label=f"s = {s:.3g}")

ax.axvline(0, color="k", linestyle="--", label="s = 1 (x = 0)")
ax.plot(0, 0, "ko")  # essentiële singulariteit z = 0

ax.set_aspect("equal")
ax.set_xlim(-2.2, 2.2)
ax.set_ylim(-2.2, 2.2)
ax.set_xlabel("Re z")
ax.set_ylabel("Im z")
ax.set_title(r"Niveaukrommen $|e^{1/z}| = s$")
ax.grid(alpha=0.3)
ax.legend()
plt.savefig(output_dir / "H5-5.5-oef4.pdf", bbox_inches="tight")
plt.close()
