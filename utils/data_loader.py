from pathlib import Path
import json
import pandas as pd

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "matches" / "sample_matches.json"

def load_dataset(path: Path = DATA_FILE) -> dict:
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)

def matches_dataframe(dataset: dict) -> pd.DataFrame:
    rows = []
    for match in dataset["matches"]:
        for innings_no, innings in enumerate(match["innings"], start=1):
            rows.append({"match_id": match["match_id"], "date": match["date"], "format": match["format"], "venue": match["venue"], "team": innings["team"], "innings": innings_no, **innings})
    return pd.DataFrame(rows)

def players_dataframe(dataset: dict) -> pd.DataFrame:
    rows = []
    for match in dataset["matches"]:
        for player in match["players"]:
            rows.append({"match_id": match["match_id"], "date": match["date"], **player})
    df = pd.DataFrame(rows)
    df["strike_rate"] = (df["runs"] / df["balls_faced"] * 100).round(2)
    df["economy_rate"] = (df["runs_conceded"] / df["overs_bowled"].replace(0, pd.NA)).round(2)
    return df

