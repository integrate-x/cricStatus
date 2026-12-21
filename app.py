import streamlit as st
import plotly.graph_objects as go
from utils.data_loader import load_dataset, matches_dataframe, players_dataframe
from utils.cricket_stats import overview_stats, aggregate_players, team_summary
from utils.insights import generate_insights

st.set_page_config(page_title="CricketIQ | Beyond the Scorecard", page_icon="??", layout="wide")
st.markdown("""<style>
.stApp {background: #0b1220; color: #f4f7fb;} .block-container {padding-top: 2rem; max-width: 1400px;}
[data-testid="stSidebar"] {background: #111b2d; border-right: 1px solid #233451;}
.hero {padding: 1.8rem 2rem; border: 1px solid #233451; border-radius: 18px; background: linear-gradient(120deg,#13243a,#0e1829); margin-bottom: 1.2rem;}
.hero h1 {font-size: 3.1rem; letter-spacing: .08em; margin: 0; color: #fff;} .hero p {color:#a9b8cc; margin:.35rem 0 0; font-size:1.05rem;}
.kpi {background:#111d30; border:1px solid #263b5b; border-radius:14px; padding:1.1rem 1.25rem;} .kpi-label{color:#8fa2bc;font-size:.85rem;text-transform:uppercase;letter-spacing:.08em}.kpi-value{font-size:2rem;font-weight:700;color:#45d483;margin-top:.25rem}
.section-title {font-size:1.25rem;font-weight:700;color:#fff;margin:1.4rem 0 .65rem;} .muted {color:#9aacc4;} .badge {display:inline-block;padding:.35rem .7rem;border-radius:20px;background:#173c35;color:#62e6a0;font-size:.8rem;}
div[data-testid="stMetric"] {background:#111d30;border:1px solid #263b5b;padding:1rem;border-radius:14px;} div[data-testid="stMetricLabel"] {color:#9aacc4;} div[data-testid="stMetricValue"] {color:#45d483;}
</style>""", unsafe_allow_html=True)

dataset = load_dataset(); innings = matches_dataframe(dataset); players = players_dataframe(dataset); stats = overview_stats(innings, players); agg = aggregate_players(players)
st.sidebar.markdown("## ?? CRICKETIQ")
page = st.sidebar.radio("Navigation", ["Overview", "Match Centre", "Player Analytics", "Team Comparison", "CricketIQ Insights", "About"])
st.sidebar.markdown("---"); st.sidebar.caption(dataset["dataset_status"])

def header():
    st.markdown('<div class="hero"><h1>CRICKETIQ</h1><p>Beyond the Scorecard.</p><p>Explore cricket. Understand performance. Discover insights.</p></div>', unsafe_allow_html=True)

def kpis():
    cols = st.columns(4)
    labels = [("Matches Available", stats["matches"]), ("Total Runs", f'{stats["runs"]:,}'), ("Total Wickets", stats["wickets"]), ("Average Run Rate", stats["run_rate"])]
    for col, (label, value) in zip(cols, labels): col.markdown(f'<div class="kpi"><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div></div>', unsafe_allow_html=True)

header()
if page == "Overview":
    kpis(); c1, c2 = st.columns([1.15, .85]);
    with c1:
        st.markdown('<div class="section-title">Recent matches</div>', unsafe_allow_html=True)
        recent = innings.drop_duplicates("match_id")[['date','match_id','format','venue']].sort_values('date', ascending=False)
        st.dataframe(recent, hide_index=True, use_container_width=True)
    with c2:
        st.markdown('<div class="section-title">Match summary</div>', unsafe_allow_html=True)
        st.dataframe(innings[['match_id','team','runs','wickets','overs']].sort_values(['match_id','team']), hide_index=True, use_container_width=True)
    c1, c2 = st.columns(2)
    with c1: st.markdown('<div class="section-title">Top-performing batters</div>', unsafe_allow_html=True); st.dataframe(agg.sort_values('runs', ascending=False)[['player','team','runs','strike_rate']].head(5), hide_index=True, use_container_width=True)
    with c2: st.markdown('<div class="section-title">Top-performing bowlers</div>', unsafe_allow_html=True); st.dataframe(agg[agg.wickets>0].sort_values('wickets', ascending=False)[['player','team','wickets','economy_rate']].head(5), hide_index=True, use_container_width=True)
elif page == "Match Centre":
    match_id = st.selectbox("Select a match", [m['match_id'] for m in dataset['matches']]); match = next(m for m in dataset['matches'] if m['match_id']==match_id)
    st.markdown(f'<div class="section-title">{match["team1"]} vs {match["team2"]} � {match["format"]}</div>', unsafe_allow_html=True); st.caption(f'{match["date"]} � {match["venue"]} � Winner: {match["winner"]}')
    cols = st.columns(2)
    for col, inn in zip(cols, match['innings']):
        with col: st.metric(inn['team'], f"{inn['runs']}/{inn['wickets']}", f"{inn['overs']} overs � RR {inn['runs']/inn['overs']:.2f} � Extras {inn['extras']}")
    fig = go.Figure();
    for inn in match['innings']: fig.add_trace(go.Scatter(x=list(range(1,len(inn['over_runs'])+1)), y=[sum(inn['over_runs'][:i]) for i in range(1,len(inn['over_runs'])+1)], mode='lines+markers', name=inn['team']))
    fig.update_layout(template='plotly_dark', title='Runs progression by over', xaxis_title='Over', yaxis_title='Cumulative runs', paper_bgcolor='#0b1220', plot_bgcolor='#0b1220', margin=dict(l=20,r=20,t=55,b=20)); st.plotly_chart(fig, use_container_width=True)
elif page == "Player Analytics":
    player = st.selectbox("Select a player", sorted(agg.player.unique())); row = agg[agg.player==player].iloc[0]; st.subheader(player); st.caption(row.team)
    cols=st.columns(6)
    for col,label,value in zip(cols,['Runs','Balls faced','Strike rate','Fours','Sixes','Wickets'],[row.runs,row.balls_faced,row.strike_rate,row.fours,row.sixes,row.wickets]): col.metric(label, value)
    st.markdown('<div class="section-title">Player record</div>', unsafe_allow_html=True); st.dataframe(agg[agg.player==player][['player','team','runs','balls_faced','strike_rate','fours','sixes','wickets','runs_conceded','overs_bowled','economy_rate']], hide_index=True, use_container_width=True)
elif page == "Team Comparison":
    summary = team_summary(innings); st.subheader("Team performance comparison"); st.dataframe(summary, hide_index=True, use_container_width=True); st.bar_chart(summary.set_index('team')[['total_runs','highest_score']])
elif page == "CricketIQ Insights":
    st.subheader("INSIGHTS BEYOND THE SCORECARD"); st.caption("Calculated from the demo dataset using transparent Python statistics.")
    for insight in generate_insights(innings, players): st.success(insight)
elif page == "About":
    st.subheader("About CricketIQ"); st.write("CricketIQ is a student innovation prototype designed to transform cricket statistics into clear, interactive insights."); st.info("Version 1.0 uses an illustrative demo dataset. It is intentionally labelled and can later be replaced by Cricsheet-derived match data without changing the dashboard architecture.")

