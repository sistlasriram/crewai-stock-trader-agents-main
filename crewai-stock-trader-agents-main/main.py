import argparse
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

from dotenv import load_dotenv

load_dotenv()

from crew import stock_crew


def run(stock: str) -> str:
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError(
            "GROQ_API_KEY is not set. Copy env_template.txt to .env and add your API key."
        )

    result = stock_crew.kickoff(inputs={"stock": stock.strip().upper()})
    print(result)
    return str(result)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Analyze a stock and get a Buy, Sell, or Hold recommendation."
    )
    parser.add_argument(
        "stock",
        nargs="?",
        default="TSLA",
        help="Ticker symbol or company name (for example TSLA or Tesla)",
    )
    args = parser.parse_args()

    try:
        run(args.stock)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1)
