# Netflix Content Trends

An exploratory analysis of the Netflix catalogue (~7,800 titles): how many titles were
added each year, and how the genre mix changed as Netflix scaled up its library.

![Titles added to Netflix per year, by genre](docs/genres_per_year.png)

## What it shows

- Additions were tiny until **2015**, then grew sharply to a peak in **2019**.
- **International Movies**, **Dramas** and **Comedies** dominate the growth, which
  matches Netflix's push into non-US content.
- The dataset ends in early **2021**, so that year's bar is partial.

## How it works

`Software.py` uses pandas to:

1. Load the dataset and drop only the rows missing the fields the analysis needs.
2. Parse `Release_Date` (the date a title was **added** to Netflix) into a year.
3. Split the comma-separated `Type` column into individual genres and `explode` it,
   one row per title–genre pair.
4. Count genres per year, print the top genres, and plot the 12 most common genres as a
   stacked bar chart with matplotlib.

A title tagged with three genres counts once for each, so the bars count genre tags,
not unique titles.

## Running it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python Software.py                                # opens the chart
python Software.py --save docs/genres_per_year.png  # saves it instead
```

## Data

`Netflix_Dataset.csv`: the public Netflix titles dataset (show ID, type, title, director,
cast, country, date added, rating, duration, genres, description).
