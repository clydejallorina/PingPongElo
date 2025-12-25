import logging
from time import time

import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

from skelo.model.elo import EloModel
from skelo.model.glicko2 import Glicko2Model

sns.set_theme(
    context="paper",
    rc={
        "figure.figsize": (10, 4.8),
        "figure.dpi": 100,
    },
)

def generate_plot(
    title: str,
    x_label: str,
    y_label: str,
    data: pd.DataFrame,
    x_column: str | None = None,
    y_column: str | None = None,
    save_to_filepath: str | None = None,
    show_plot: bool = True,
):
    if x_column is None:
        x_column = x_label
    if y_column is None:
        y_column = y_label
    title = title.strip()
    
    plot = sns.lineplot(
        data=data,
        x=x_column,
        y=y_column,
        hue="key",
        style="key",
        markers=True,
    )
    sns.move_legend(plot, "upper left", bbox_to_anchor=(1, 1), title="Player")
    plot.set_title(title)
    plot.set_xlabel(x_label)
    plot.set_ylabel(y_label)
    plt.tight_layout()
    
    if save_to_filepath is not None and save_to_filepath != "":
        plot.get_figure().savefig(save_to_filepath, format="png", dpi=300, bbox_inches="tight")
        logging.info("Saved plot to '%s'", save_to_filepath)

    if show_plot:
        plt.show()

def show_elo_plot_for_players(
    model: EloModel,
    players: list[str] = [],
    save_to_disk: bool = False,
    show_plot: bool = True,
):
    if any([player not in model.keys for player in players]):
        logging.error("Failed to find player '%s' in this model. Are you sure this player has already played?")
        return
    
    if len(players) == 0:
        players = model.keys
    
    df = model.to_frame(players)
    del df["valid_to"]
    df["valid_from"] = pd.to_datetime(df["valid_from"], unit="s")
    
    generate_plot(
        title=f"Elo Ratings for {', '.join(players)}",
        x_label="Match Date",
        y_label="Elo Rating",
        data=df,
        x_column="valid_from",
        y_column="rating",
        save_to_filepath=f"graphs/elo-{time():.0f}.png" if save_to_disk else None,
        show_plot=show_plot,
    )

def show_glicko_plot_for_players(
    model: Glicko2Model,
    players: list[str] = [],
    save_to_disk: bool = False,
    show_plot: bool = True,
):
    if any([player not in model.keys for player in players]):
        logging.error("Failed to find player '%s' in this model. Are you sure this player has already played?")
        return
    
    if len(players) == 0:
        players = model.keys
    
    df = model.to_frame(players)
    del df["valid_to"]
    df["valid_from"] = pd.to_datetime(df["valid_from"], unit="s")
    df["rating_deviation"] = df.apply(
        func=lambda row: row["rating"][1],
        axis=1,
    )
    df["rating"] = df.apply(
        func=lambda row: row["rating"][0],
        axis=1,
    )
    
    generate_plot(
        title=f"Glicko-2 Ratings for {', '.join(players)}",
        x_label="Match Date",
        y_label="Glicko-2 Rating",
        data=df,
        x_column="valid_from",
        y_column="rating",
        save_to_filepath=f"graphs/glicko2-{time():.0f}.png" if save_to_disk else None,
        show_plot=show_plot,
    )

def show_plot_for_players(
    model: EloModel | Glicko2Model,
    players: list[str] = [],
    save_to_disk: bool = False,
    show_plot: bool = True,
):
    if type(model) is EloModel:
        show_elo_plot_for_players(model, players, save_to_disk, show_plot)
        return
    
    if type(model) is Glicko2Model:
        show_glicko_plot_for_players(model, players, save_to_disk, show_plot)
        return
    
    return
