import pandas as pd

def overview_stats(innings: pd.DataFrame, players: pd.DataFrame) -> dict:
    return {"matches": innings["match_id"].nunique(), "runs": int(innings["runs"].sum()), "wickets": int(innings["wickets"].sum()), "run_rate": round(innings["runs"].sum() / innings["overs"].sum(), 2)}

def aggregate_players(players: pd.DataFrame) -> pd.DataFrame:
    grouped = players.groupby(["player", "team"], as_index=False).agg(runs=("runs", "sum"), balls_faced=("balls_faced", "sum"), fours=("fours", "sum"), sixes=("sixes", "sum"), wickets=("wickets", "sum"), runs_conceded=("runs_conceded", "sum"), overs_bowled=("overs_bowled", "sum"))
    grouped["strike_rate"] = (grouped["runs"] / grouped["balls_faced"] * 100).round(2)
    grouped["economy_rate"] = (grouped["runs_conceded"] / grouped["overs_bowled"].replace(0, pd.NA)).round(2)
    return grouped

def team_summary(innings: pd.DataFrame) -> pd.DataFrame:
    return innings.groupby("team", as_index=False).agg(total_runs=("runs", "sum"), total_wickets=("wickets", "sum"), average_scoring_rate=("runs", lambda x: round(x.sum() / len(x), 2)), highest_score=("runs", "max"))

