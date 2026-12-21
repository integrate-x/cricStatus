def generate_insights(innings, players):
    batter = players.groupby("player", as_index=False)["runs"].sum().sort_values("runs", ascending=False).iloc[0]
    bowlers = players[players["wickets"] > 0].copy()
    bowlers["economy"] = bowlers["runs_conceded"] / bowlers["overs_bowled"]
    bowler = bowlers.sort_values("economy").iloc[0]
    over_values = [(match["match_id"], i + 1, runs) for _, match in innings.iterrows() for i, runs in enumerate(match["over_runs"])]
    highest_over = max(over_values, key=lambda x: x[2])
    return [f"{batter['player']} leads the dataset with {int(batter['runs'])} runs.", f"{bowler['player']} is the most economical listed bowler at {bowler['economy']:.2f} runs per over.", f"The highest-scoring over is over {highest_over[1]} in {highest_over[0]}, producing {highest_over[2]} runs.", "Powerplay and death-over phase analysis can be added when ball-by-ball data is integrated."]

