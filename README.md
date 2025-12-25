# Elo/Glicko-2 Calculator and Plotter

This repo is for generating graphs and calculating ratings of players. Thanks to the [skelo](https://pypi.org/project/skelo/) library for implementing the Elo calculations. Thanks to [glicko2](https://pypi.org/project/glicko2/) for its Glicko-2 calculations.

## Command

```sh
$ python .\main.py -h
usage: main.py [-h] [-r {ELO,GLICKO2}] [-p] [-s] [--player PLAYER] csv

Generate Elo/Glicko2 data for a given set of CSV data

positional arguments:
  csv

options:
  -h, --help            show this help message and exit
  -r {ELO,GLICKO2}, --rating {ELO,GLICKO2}
                        Which rating system to use (ELO or GLICKO2), Glicko-2 by default
  -p, --plot            Whether to display plots for the rating system
  -s, --save-plot       Whether to save plots to disk (stored in ./graphs/)
  --player PLAYER       Only display stats for this specific player
```

> **NOTE**: `--plot` and `--save-plot` are both independent of each other. This means that you can generate a plot without viewing it, or view a plot without saving it.

> **NOTE**: Multiple players can be targetted just by doing `--player <PlayerName>` as many times as necessary

## Input

This program expects an input CSV with the following columns (and the appropriate data types):

- `Date Time` - Date and time when a match was recorded. Expected format is something like `May 29 2025 4:59 PM`
- `Player A Name`
- `Player B Name`
- `Player A Sets Won` - Sets won by Player A, has to be an integer
- `Player B Sets Won` - Sets won by Player B, has to be an integer

Other columns *may* be added in, but are superflouous and may slightly affect performance.
