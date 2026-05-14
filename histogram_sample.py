"""
Sample script: draw a histogram with matplotlib.

Requires: pip install matplotlib numpy
"""

from pathlib import Path

import matplotlib
import numpy as np
import matplotlib.pyplot as plt


def main() -> None:
    rng = np.random.default_rng(seed=42)
    # Synthetic data: mix of two normal-ish clusters
    data = np.concatenate(
        [
            rng.normal(loc=50.0, scale=8.0, size=800),
            rng.normal(loc=75.0, scale=5.0, size=400),
        ]
    )

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(data, bins=30, color="steelblue", edgecolor="white", alpha=0.9)
    ax.set_xlabel("Value")
    ax.set_ylabel("Count")
    ax.set_title("Sample histogram (two overlapping normal mixtures)")
    ax.grid(axis="y", linestyle="--", alpha=0.35)

    plt.tight_layout()
    if str(matplotlib.get_backend()).lower() == "agg":
        out = Path(__file__).resolve().with_name("histogram_sample_output.png")
        fig.savefig(out, dpi=150)
        print(f"Saved {out}")
    else:
        plt.show()


if __name__ == "__main__":
    main()
