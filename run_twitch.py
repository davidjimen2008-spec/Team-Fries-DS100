"""Run the Twitch portion independently while other datasets are pending."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from data_cleaning import load_csv, clean_twitch

def main():
    """Read Twitch CSV, calculate watch hours and save a chart and text results."""
    root = Path(__file__).parent
    path = root / "data" / "twitch.csv"
    if not path.exists():
        path = root / "data" / "Twitch.csv"
    twitch = clean_twitch(load_csv(path))
    top = twitch.groupby("Game")["Hours_watched"].sum().nlargest(10)
    (root / "results").mkdir(exist_ok=True)
    (root / "charts").mkdir(exist_ok=True)
    text = "Top Twitch categories by observed watch hours\n" + top.to_string()
    (root / "results" / "twitch_analysis.txt").write_text(text, encoding="utf-8")
    print(text)
    ax = top.sort_values().plot.barh(color="#9146ff", figsize=(11, 6))
    ax.set(title="Top 10 Twitch categories in the dataset",
           xlabel="Total hours watched (observed months)", ylabel="Category")
    plt.tight_layout()
    plt.savefig(root / "charts" / "twitch_top_games.png", dpi=180)
    plt.close()

if __name__ == "__main__":
    main()
