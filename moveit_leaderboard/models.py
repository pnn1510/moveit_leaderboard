import pandas as pd
from pydantic import BaseModel, RootModel
from typing import List


class Athlete(BaseModel):
    rank: int
    name: str
    company: str
    points: int
    streak: int
    activities: int
    data_uid: str


# Using Pydantic V2 RootModel to handle an un-keyed JSON array list
class AthleteList(RootModel[List[Athlete]]):
    pass


# In-memory cache
class Cache:
    def __init__(self):
        self.df: pd.DataFrame | None = None
        # Set to None initially so frontend doesn't get a fake "loaded" timestamp
        self.last_updated: pd.Timestamp | None = None
        self.is_refreshing: bool = False
