"""Run the Team Fries DS100 video game data analysis."""
import argparse
from pathlib import Path

from data_cleaning import load_csv, clean_sales, clean_steam, clean_twitch
from game_analyzer import GameAnalyzer
from visualizations import make_charts


def main() -> None:
    """Load, clean, combine, analyze, and plot downloaded video game datasets.

    Args:
        None; optional --turtle CLI flag displays the drawing.
    Returns:
        None; saves results and chart image files.
    """
    parser = argparse.ArgumentParser(description="Team Fries video game data analysis")
    parser.add_argument("--turtle", action="store_true",
                        help="Display a turtle drawing in a desktop window")
    args = parser.parse_args()
    data_dir = Path(__file__).parent / "data"
    sales = clean_sales(load_csv(data_dir / "vgsales.csv"))
    steam = clean_steam(load_csv(data_dir / "steam.csv"))
    twitch = clean_twitch(load_csv(data_dir / "twitch.csv"))
    analyzer = GameAnalyzer(sales, steam, twitch)
    analyzer.merge_data()
    summaries = analyzer.summarize_pandas()
    stats = analyzer.compute_numpy_stats()
    results_file = analyzer.save_results(Path(__file__).parent / "results/analysis.txt", summaries, stats)
    charts = make_charts(analyzer, Path(__file__).parent / "charts")
    print(f"Saved results to {results_file}")
    for chart in charts:
        print(f"Saved chart to {chart}")
    if args.turtle:
        analyzer.draw_turtle_coins()


if __name__ == "__main__":
    main()
