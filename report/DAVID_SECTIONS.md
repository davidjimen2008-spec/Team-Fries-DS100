# David Jimenez — report sections 7–9 (draft)

## 7. Running the program
Use Python 3.10 or newer with Tk support for turtle. Open a terminal in the project folder. Install dependencies with `python -m pip install -r requirements.txt`. The requirements list pandas, NumPy, Matplotlib, Seaborn and scikit-learn (the latter is optional for the current analysis). Download the three original CSV datasets and place them in data/ as vgsales.csv, steam.csv and twitch.csv (the existing Twitch.csv is also accepted by run_twitch.py). Run `python main.py` to generate the results and charts. Run `python main.py --turtle` to display the turtle coins and capture a screenshot. To run the Twitch portion independently, use `python run_twitch.py`. Verify outputs before submission.

## 8. Code documentation
| Class/function | Input | Output and purpose |
|---|---|---|
| load_csv | CSV path | Raw DataFrame; prints preview and schema |
| _inspect_cleaned | DataFrame, label | Same DataFrame; prints cleaned preview and schema |
| _require_columns | DataFrame, required columns, label | None; raises error for missing columns |
| normalize_title | Game title | Standardized string for merging |
| clean_sales | Raw sales DataFrame | Cleaned sales DataFrame |
| clean_steam | Raw Steam DataFrame | Cleaned DataFrame with positive review percentage |
| clean_twitch | Raw Twitch DataFrame | Cleaned DataFrame with numeric metrics and title key |
| GameAnalyzer.__init__ | Three cleaned DataFrames | Initializes object attributes |
| GameAnalyzer.merge_data | Stored DataFrames | Merged title-level DataFrame |
| GameAnalyzer.summarize_pandas | Stored DataFrames | Dictionary of grouped summaries |
| GameAnalyzer.compute_numpy_stats | Stored DataFrames | Dictionary of statistics and correlations |
| GameAnalyzer.save_results | Path, summaries, statistics | Path to saved text file |
| GameAnalyzer.draw_turtle_coins | Number of genres | Displays data-driven coins; no return value |
| make_charts | Analyzer object, output directory | List of saved chart paths |
| main (main.py) | Optional --turtle command-line flag | Runs combined pipeline; no return value |
| main (run_twitch.py) | No arguments | Saves independent Twitch chart and text results |

## 9. Resources
- Video Game Sales: https://www.kaggle.com/datasets/gregorut/videogamesales
- Steam Store Games: https://www.kaggle.com/datasets/nikdavis/steam-store-games
- Evolution of Top Games on Twitch: https://www.kaggle.com/datasets/rankirsh/evolution-of-top-games-on-twitch
- Python documentation: https://docs.python.org/3/
- pandas documentation: https://pandas.pydata.org/docs/
- NumPy documentation: https://numpy.org/doc/
- Matplotlib documentation: https://matplotlib.org/stable/
- Seaborn documentation: https://seaborn.pydata.org/
- Turtle documentation: https://docs.python.org/3/library/turtle.html
- AI disclosure: ChatGPT inspected the repository and helped draft the independent Twitch runner and these report sections. David should run the code, verify outputs, and explain its logic before submission. Add other resources and AI assistance actually used by each team member. Confirm dataset licenses and currency from original sources.

## Part 6 — David's ethics response (draft for personal review)
Twitch watch hours do not necessarily measure the quality of a game. Popular streamers, esports tournaments and the amount of time a category appears in the dataset can affect its total watch hours. The dataset also includes only observed top categories, so smaller games may be underrepresented. A relationship between sales and watch hours would not prove that one causes the other. To reduce misleading interpretation, the independent Twitch chart labels the data as categories and explicitly states that watch hours cover observed months, rather than implying that the totals represent all games or all time. The combined analysis should also report how many titles match across datasets. This helps readers understand the limitations of the comparison.

**Before submitting:** Confirm the real data, run the program, capture turtle screenshot, check documentation against final code, and revise this draft to reflect actual work and testing. Do not claim unperformed checks.
