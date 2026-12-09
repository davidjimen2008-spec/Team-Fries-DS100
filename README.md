# Team Fries — DS100 Final Project

**Title:** Video Game Sales, Steam Ratings, and Twitch Popularity  
**Course:** DS100 Section 001 · **Due:** December 14, 2026 at 11:59 p.m. ET  
**Status:** Project scaffold created. Real datasets, analysis, visualizations, and report still need completion.

## Team
| Name | UCID | Area |
|---|---|---|
| Harshdeepsingh Majethiya | hsm4 | Video game sales, pandas summaries, genre and yearly charts, report sections 1–3 |
| Remy Hunt | rgh22 | Steam data, merging and NumPy calculations, Steam scatter, report sections 4–6 |
| David Jimenez | dj364 | Twitch data, results output, turtle art, Twitch chart, program entry point, report sections 7–9 |

Everyone contributes to ethics, documentation, testing, and presentation.

## Research questions
1. Which game genres sell the most copies worldwide?
2. Do games that sell well also attract more Twitch watch hours?
3. Do cheaper Steam games have better positive-review percentages?

## Datasets — download separately and check the licenses
- Video Game Sales: https://www.kaggle.com/datasets/gregorut/videogamesales
- Steam Store Games: https://www.kaggle.com/datasets/nikdavis/steam-store-games
- Evolution of Top Games on Twitch: https://www.kaggle.com/datasets/rankirsh/evolution-of-top-games-on-twitch

The plan's row counts are estimates; inspect the downloaded files to verify schemas and counts. Each data file must have 100+ rows. Dataset filenames in this repository are standardized as `data/vgsales.csv`, `data/steam.csv`, and `data/twitch.csv`. Upload the actual files; do not substitute synthetic data. Check each dataset's sharing terms before committing its data file.

## Getting started (Python 3.10+)
```bash
python -m pip install -r requirements.txt
python main.py
```
The program checks that all data files are present and tells you what is missing. Turtle needs a desktop Python installation with Tk support; it may not work in headless or browser-only environments.

## Architecture
- `data_cleaning.py`: `load_csv`, `clean_sales`, `clean_steam`, `clean_twitch`.
- `game_analyzer.py`: `GameAnalyzer` class, merging, pandas summaries, NumPy statistics, results file, and turtle coins.
- `visualizations.py`: four Matplotlib/Seaborn charts saved to `charts/`.
- `main.py`: run the analysis and save results, optionally display turtle drawing.
- `tests/`: smoke tests using tiny **synthetic test fixtures only**, not a substitute for assignment datasets.
- `report/`: report outline and documentation.

## Planned outputs
- `results/analysis.txt`
- `charts/sales_by_genre.png`
- `charts/sales_by_year.png`
- `charts/steam_price_vs_rating.png`
- `charts/twitch_top_games.png`
- `charts/turtle_coins.png` (save a screenshot; tkinter/turtle screenshot export varies by system)

## Important analysis choices
- Normalize game titles, but inspect ambiguous matches manually.
- Aggregate sales by title across platforms and Twitch hours across months **before** merging to avoid duplicate Cartesian joins.
- Treat positive rating % as `positive_ratings / (positive_ratings + negative_ratings) * 100`; exclude unrated games from that analysis.
- Compare games only where both sources have a match, and report match counts and possible selection bias.
- Distinguish correlation from causation and document data licensing and AI assistance.

## DS100 checklist
- [ ] Three real CSV datasets (100+ rows each), cleaned with printed `head()` and `info()` before and after
- [ ] Class with `__init__`, 2+ attributes, and 3+ additional methods; 3+ outside functions; docstrings
- [ ] At least two pandas summary operations; NumPy array statistics; merges; results saved
- [ ] At least three plotting-library charts (two chart types) and one data-driven turtle visualization
- [ ] Title, labeled axes/units, legends as needed, image files
- [ ] One-page ethics discussion of 3+ questions and one actual ethical improvement
- [ ] Report with plans, findings, problems, classes, results, graphics, execution, docs, resources, AI disclosure
- [ ] Every member contributes and presents; final Canvas report + ZIP submitted
- [ ] Optional bonus: extra data, visualizations, scikit-learn

**Project is not complete until the real datasets, outputs, report, and presentation have been verified.**
