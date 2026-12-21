# CricketIQ - Beyond the Scorecard

CricketIQ is a Streamlit cricket analytics dashboard prototype. Version 1.0 uses a small, clearly labelled illustrative dataset so the interface works locally without paid APIs or external services.

## Run on Windows 11

```powershell
cd CricketIQ
py -m venv .venv
\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown by Streamlit, normally `http://localhost:8501`.

## Structure

- `app.py` - Streamlit interface and navigation
- `utils/data_loader.py` - JSON loading and normalisation
- `utils/cricket_stats.py` - KPIs, player aggregation and team summaries
- `utils/insights.py` - transparent calculated observations
- `data/matches/sample_matches.json` - demo data, explicitly not historical records

To integrate Cricsheet later, add a new loader that converts its JSON into the same match/innings/player shape. The UI modules can then remain largely unchanged.

