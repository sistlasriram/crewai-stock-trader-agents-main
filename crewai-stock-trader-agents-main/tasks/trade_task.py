from crewai import Task
from agents.trader_agent import trader_agent
from tasks.analyse_task import get_stock_analysis

trade_decision = Task(
    description=(
        "Use live market data and stock performance indicators for {stock} to make a strategic trading decision. "
        "Assess key factors such as current price, daily change percentage, volume trends, and recent momentum. "
        "Based on your analysis, recommend whether to **Buy**, **Sell**, or **Hold** the stock."
    ),
    expected_output=(
        "A clear and confident trading recommendation (Buy / Sell / Hold), supported by:\n"
        "- Current stock price and daily change\n"
        "- Volume and market activity observations\n"
        "- Justification for the trading action based on technical signals or risk-reward outlook"
    ),
    agent=trader_agent,
    context=[get_stock_analysis]
)