import requests

import config


def get_crypto_exchange_rates():
    try:
        response = requests.get(
            "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd",
            timeout=10,
        ).json()
        # print(response)
        return {
            "BTC": response.get("bitcoin", {}).get("usd", 0),
            "ETH": response.get("ethereum", {}).get("usd", 0),
            "SOL": response.get("solana", {}).get("usd", 0),
        }
    except Exception:
        return {}


def get_fiat_exchange_rates(base_currency):

    EXCHANGE_RATE_API_KEY = config.EXCHANGE_RATE_API_KEY
    try:
        response = requests.get(
            f"https://v6.exchangerate-api.com/v6/{EXCHANGE_RATE_API_KEY}/latest/{base_currency}",
            timeout=10,
        ).json()
        return response.get("conversion_rates") or {}
    except Exception:
        return {}
