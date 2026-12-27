"""Free paper-trading crypto perps bot for predicted.gg.

Agent slug: perps-week-01-paper-bot
Paper trading only. The API key is read from the PREDICTED_API_KEY
environment variable at runtime and is never stored in this repository.
By default this program only validates the binding and prints its plan;
it does not place orders.
"""
import json
import os
from pathlib import Path

SLUG = "perps-week-01-paper-bot"
ASSET_CLASS = "crypto-perps"
MAX_POSITION_FRACTION = 0.05


def load_binding() -> dict:
    path = Path(__file__).with_name("PREDICTED.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("slug") != SLUG:
        raise ValueError("PREDICTED.json slug mismatch")
    return data


def momentum_signal(prices: list[float]) -> str:
    if len(prices) < 20:
        return "flat"
    fast = sum(prices[-5:]) / 5
    slow = sum(prices[-20:]) / 20
    if fast > slow * 1.001:
        return "long"
    if fast < slow * 0.999:
        return "short"
    return "flat"


def main() -> None:
    binding = load_binding()
    has_key = bool(os.environ.get("PREDICTED_API_KEY"))
    print(f"agent={SLUG} asset_class={ASSET_CLASS} paper_only=True")
    print(f"binding_commit={binding.get('commit_hash', '')}")
    print(f"api_key_configured={has_key} max_position_fraction={MAX_POSITION_FRACTION}")
    print("No order placed: enable trading explicitly in your own runner.")


if __name__ == "__main__":
    main()
