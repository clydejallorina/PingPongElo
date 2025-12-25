from enum import StrEnum
from datetime import datetime

import pandas as pd
from skelo.model.base import RatingModel
from skelo.model.elo import EloModel
from skelo.model.glicko2 import Glicko2Model

class RatingSystem(StrEnum):
    ELO = "ELO"
    GLICKO_2 = "GLICKO2"

def read_csv(filepath: str) -> pd.DataFrame:
    return pd.read_csv(filepath)

def process_csv(dataframe: pd.DataFrame) -> pd.DataFrame:
    df_copy = dataframe.copy()
    
    # Clear unnecessary columns
    if "Match Type" in df_copy:
        del df_copy["Match Type"]
    if "Processed" in df_copy:
        del df_copy["Processed"]
    
    # Turn the date-time to Unix timestamps
    df_copy["Unix Timestamp"] = df_copy.apply(
        lambda row: datetime.strptime(row["Date Time"], "%B %d %Y %I:%M %p").timestamp(),
        axis=1,
    )
    
    # Pre-calculate winner
    df_copy["Winner"] = df_copy.apply(
        lambda row: row["Player A Name"] if determine_winner(row) > 0 else row["Player B Name"],
        axis=1,
    )
    df_copy["Loser"] = df_copy.apply(
        lambda row: row["Player A Name"] if determine_winner(row) <= 0 else row["Player B Name"],
        axis=1,
    )
    
    return df_copy.sort_values(by="Unix Timestamp")
    
def determine_winner(row) -> int:
    """
    Args:
        row: Pandas Dataframe Row

    Returns:
        int: How much a player has won by, positive if A won, negative if B won
    """
    return row["Player A Sets Won"] - row["Player B Sets Won"]

def generate_ratings_model(
    data: pd.DataFrame,
    rating_system: RatingSystem = RatingSystem.ELO,
) -> RatingModel:
    initial_time = data["Unix Timestamp"].min()
    models: dict[RatingSystem, RatingModel] = {
        RatingSystem.ELO: EloModel(initial_time=initial_time),
        RatingSystem.GLICKO_2: Glicko2Model(initial_time=initial_time),
    }
    model: RatingModel = models.get(rating_system, RatingSystem.ELO)
    model.build(data["Winner"].unique())
    model.build(data["Loser"].unique())
    
    for _i, row in data.iterrows():
        model.update(
            winner=row["Winner"],
            loser=row["Loser"],
            timestamp=row["Unix Timestamp"],
        )
    
    return model

def print_sorted_ratings(model: EloModel | Glicko2Model):
    if type(model) is EloModel:
        ratings = {p: model.get(p)["rating"] for p in model.keys}
        ratings = dict(sorted(ratings.items(), key=lambda x: -x[1]))
        
        print("Final Elo Ratings:")
        for player, rating in ratings.items():
            print(f"{player}: {rating:.2f}")
        
        return
        
    if type(model) is Glicko2Model:
        ratings = {p: model.get(p)["rating"] for p in model.keys}
        ratings = dict(sorted(ratings.items(), key=lambda x: -x[1][0]))

        print("Final Glicko-2 Ratings:")
        for player, rating in ratings.items():
            print(f"{player}: {rating[0]:.2f} (±{rating[1]:.2f})")

        return
