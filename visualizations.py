"""Four required plotting-library charts for Team Fries."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Save image files without requiring a display.
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def make_charts(analyzer, output_dir: str | Path = "charts") -> list[Path]:
    """Create four labeled charts from cleaned and summarized game data.

    Args:
        analyzer: GameAnalyzer instance with cleaned data.
        output_dir: Directory for PNG outputs.
    Returns:
        List of saved chart paths.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    outputs = []
    summaries = analyzer.summarize_pandas()

    fig, ax = plt.subplots(figsize=(11, 6))
    summaries["genre_sales"].plot.bar(ax=ax, color="#2563eb")
    ax.set(title="Worldwide video game copies sold by genre",
           xlabel="Genre", ylabel="Global sales (millions of copies)")
    fig.tight_layout()
    outputs.append(output_dir / "sales_by_genre.png")
    fig.savefig(outputs[-1], dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(11, 6))
    summaries["year_sales"].plot(ax=ax, marker="o", markersize=3, color="#0f766e")
    ax.set(title="Worldwide video game sales by release year",
           xlabel="Release year", ylabel="Global sales (millions of copies)")
    fig.tight_layout()
    outputs.append(output_dir / "sales_by_year.png")
    fig.savefig(outputs[-1], dpi=180)
    plt.close(fig)

    steam = analyzer.steam_df.dropna(subset=["price", "positive_pct"]).copy()
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(data=steam, x="price", y="positive_pct",
                    alpha=0.25, s=20, ax=ax)
    ax.set(title="Steam game price vs positive review percentage",
           xlabel="Listed Steam price (USD, verify dataset currency)",
           ylabel="Positive reviews (%)")
    fig.tight_layout()
    outputs.append(output_dir / "steam_price_vs_rating.png")
    fig.savefig(outputs[-1], dpi=180)
    plt.close(fig)

    tw = (analyzer.twitch_df.groupby("title_key", as_index=False)["Hours_watched"]
          .sum().nlargest(10, "Hours_watched").sort_values("Hours_watched"))
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.barplot(data=tw, x="Hours_watched", y="title_key", color="#9146ff", ax=ax)
    ax.set(title="10 most-watched games in the Twitch dataset",
           xlabel="Total hours watched (hours, observed months)",
           ylabel="Game")
    fig.tight_layout()
    outputs.append(output_dir / "twitch_top_games.png")
    fig.savefig(outputs[-1], dpi=180)
    plt.close(fig)
    return outputs
