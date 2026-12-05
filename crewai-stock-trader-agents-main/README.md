# crewai-stock-trader-agents

This CrewAI application analyzes a public stock with live Yahoo Finance data and returns a Buy, Sell, or Hold recommendation.

## Setup

Requires Python 3.12 or a compatible supported Python version.

```powershell
py -3.12 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item env_template.txt .env
```

Add your Groq API key to `.env`.
You can optionally change `GROQ_MODEL` if your Groq account has access to another model.

## Run

```powershell
python main.py TSLA
python main.py Tesla
python main.py AAPL
```
