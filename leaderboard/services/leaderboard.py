from moveit_leaderboard.services.athletes import (
    get_raw_athlete_activities_by_uid,
    filter_athlete,
    get_athlete,
)
import pandas as pd


def build_leaderboard() -> pd.DataFrame:
    raw_data = filter_athlete(get_athlete())
    df = pd.DataFrame([athlete.model_dump() for athlete in raw_data])

    def fetch_athlete_activities(uid: str) -> pd.DataFrame:
        resp = get_raw_athlete_activities_by_uid(uid)
        activities = resp.json().get("result", [])
        df = pd.DataFrame(activities)
        if df.empty:
            return df
        df["uid"] = uid
        return df

    activity_frames = [
        fetch_athlete_activities(a["data_uid"]) for a in df.to_dict("records")
    ]
    activities_df = pd.concat(activity_frames, ignore_index=True)

    agg = (
        activities_df.groupby(["uid", "type"])["distanceKm"]
        .sum()
        .unstack(fill_value=0)
        .reset_index()
    )

    df = df.merge(agg, left_on="data_uid", right_on="uid", how="left").drop(
        columns="uid"
    )
    return df
