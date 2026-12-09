"""Pandas/NumPy analysis, results export, and data-driven turtle drawing."""
from pathlib import Path
import math

import numpy as np
import pandas as pd


class GameAnalyzer:
    """Analyze sales, Steam ratings, and Twitch watch hours together.

    Attributes:
        sales_df: Cleaned Video Game Sales DataFrame.
        steam_df: Cleaned Steam games DataFrame.
        twitch_df: Cleaned Twitch monthly DataFrame.
        merged_df: Matchable title-level data from all three sources.
    """

    def __init__(self, sales_df: pd.DataFrame, steam_df: pd.DataFrame,
                 twitch_df: pd.DataFrame) -> None:
        """Store the cleaned DataFrames and initialize merged_df.

        Args:
            sales_df: Cleaned sales DataFrame.
            steam_df: Cleaned Steam DataFrame.
            twitch_df: Cleaned Twitch DataFrame.
        Returns:
            None.
        """
        self.sales_df = sales_df
        self.steam_df = steam_df
        self.twitch_df = twitch_df
        self.merged_df = pd.DataFrame()

    def merge_data(self) -> pd.DataFrame:
        """Merge aggregated game titles, retaining only matched title keys.

        Args:
            None.
        Returns:
            Three-source matched DataFrame; pairwise merges are saved too.
        """
        sales = (self.sales_df.groupby("title_key", as_index=False)
                 .agg(Global_Sales=("Global_Sales", "sum")))
        twitch = (self.twitch_df.groupby("title_key", as_index=False)
                  .agg(Hours_watched=("Hours_watched", "sum")))
        steam = (self.steam_df.groupby("title_key", as_index=False)
                 .agg(price=("price", "median"),
                      positive_ratings=("positive_ratings", "sum"),
                      negative_ratings=("negative_ratings", "sum")))
        total = steam["positive_ratings"] + steam["negative_ratings"]
        steam["positive_pct"] = 100 * steam["positive_ratings"] / total.where(total > 0)
        self.sales_twitch_df = sales.merge(twitch, on="title_key", how="inner",
                                           validate="one_to_one")
        self.merged_df = self.sales_twitch_df.merge(
            steam[["title_key", "price", "positive_pct"]],
            on="title_key", how="inner", validate="one_to_one")
        print(f"Sales+Twitch matches: {len(self.sales_twitch_df):,}; "
              f"all three matches: {len(self.merged_df):,}")
        return self.merged_df

    def summarize_pandas(self) -> dict[str, pd.DataFrame | pd.Series]:
        """Calculate genre/year sales, platform counts, and price summary.

        Args:
            None.
        Returns:
            Dictionary of pandas aggregation results.
        """
        return {
            "genre_sales": self.sales_df.groupby("Genre")["Global_Sales"].sum().sort_values(ascending=False),
            "year_sales": self.sales_df.groupby("Year")["Global_Sales"].sum().sort_index(),
            "platform_counts": self.sales_df["Platform"].value_counts(),
            "steam_price_summary": self.steam_df["price"].describe(),
            "twitch_top": self.twitch_df.groupby("title_key")["Hours_watched"].sum().nlargest(10),
        }

    def compute_numpy_stats(self) -> dict[str, float]:
        """Compute NumPy distribution statistics and pairwise correlations.

        Args:
            None.
        Returns:
            Dictionary of numerical results; undefined correlations are NaN.
        """
        sales = self.sales_df["Global_Sales"].dropna().to_numpy(dtype=float)
        prices = self.steam_df["price"].dropna().to_numpy(dtype=float)
        hours = self.twitch_df["Hours_watched"].dropna().to_numpy(dtype=float)
        out = {
            "mean_sales_millions": float(np.mean(sales)),
            "median_sales_millions": float(np.median(sales)),
            "std_sales_millions": float(np.std(sales)),
            "p90_sales_millions": float(np.percentile(sales, 90)),
            "mean_steam_price": float(np.mean(prices)),
            "median_steam_price": float(np.median(prices)),
            "total_twitch_hours": float(np.sum(hours)),
        }
        pairs = [
            ("sales_vs_twitch_r", self.sales_twitch_df if hasattr(self, "sales_twitch_df") else pd.DataFrame(),
             "Global_Sales", "Hours_watched"),
            ("price_vs_rating_r", self.steam_df, "price", "positive_pct"),
        ]
        for name, df, x, y in pairs:
            valid = df[[x, y]].replace([np.inf, -np.inf], np.nan).dropna() if x in df and y in df else pd.DataFrame()
            out[name] = float(np.corrcoef(valid[x], valid[y])[0, 1]) if len(valid) >= 2 and valid[x].nunique() > 1 and valid[y].nunique() > 1 else math.nan
        return out

    def save_results(self, path: str | Path, summaries: dict, stats: dict) -> Path:
        """Save pandas summaries and NumPy findings to a text file.

        Args:
            path: Destination text file.
            summaries: Results from summarize_pandas.
            stats: Results from compute_numpy_stats.
        Returns:
            Path of the saved text file.
        """
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        lines = ["TEAM FRIES — DS100 DATA ANALYSIS", "",
                 f"Sales/Twitch matching titles: {len(getattr(self, 'sales_twitch_df', []))}",
                 f"Three-way matching titles: {len(self.merged_df)}", ""]
        for heading, summary in summaries.items():
            lines += [heading.upper(), summary.to_string(), ""]
        lines += ["NUMPY RESULTS"]
        lines += [f"{key}: {value:.5g}" for key, value in stats.items()]
        lines += ["", "Interpret correlations carefully: association is not causation."]
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return path

    def draw_turtle_coins(self, top_n: int = 5) -> None:
        """Draw genre-labeled Mario-style coins using genre sales for coin areas.

        Args:
            top_n: Number of top-selling genres to display.
        Returns:
            None; displays a turtle window for screenshot capture.
        """
        import turtle
        totals = self.summarize_pandas()["genre_sales"].head(top_n)
        if totals.empty or float(totals.max()) <= 0:
            raise ValueError("No positive genre sales available for turtle drawing.")
        screen = turtle.Screen()
        screen.title("Team Fries — Top Genre Sales Coins (area scaled)")
        screen.setup(width=max(780, top_n * 145 + 100), height=420)
        artist = turtle.Turtle(visible=False)
        artist.speed(0)
        max_total = float(totals.max())
        spacing = 135
        start_x = -spacing * (len(totals) - 1) / 2
        for i, (genre, value) in enumerate(totals.items()):
            radius = 43 * math.sqrt(float(value) / max_total)
            x, y = start_x + i * spacing, 0
            artist.penup()
            artist.goto(x, y - radius)
            artist.pendown()
            artist.color("#a16207", "#facc15")
            artist.begin_fill()
            artist.circle(radius)
            artist.end_fill()
            artist.penup()
            artist.goto(x, y - 4)
            artist.color("#854d0e")
            artist.write("$", align="center", font=("Arial", max(13, int(radius)), "bold"))
            artist.goto(x, -80)
            artist.color("black")
            artist.write(str(genre), align="center", font=("Arial", 10, "normal"))
            artist.goto(x, -102)
            artist.write(f"{float(value):.1f}M", align="center", font=("Arial", 9, "normal"))
        screen.mainloop()
