import conversion
import crypto_transfers
import deposit
import loans
import points
import savings
import staking
import transfer
import withdrawal
from nlp import command_parser

FIAT_CURRENCIES = {"PKR", "USD"}
CRYPTO_ASSETS = {"BTC", "ETH", "SOL"}
ALL_UNITS = FIAT_CURRENCIES | CRYPTO_ASSETS


# private helper function to extract the amount, units, and recipient from the command tokens
def _extract_args(tokens):
    amount = None
    units = []
    recipient = None

    for token in tokens:
        if token.startswith("@") and recipient is None:
            recipient = token.lstrip("@")
        elif token.upper() in ALL_UNITS:
            units.append(token.upper())
        elif amount is None:
            try:
                amount = float(token)
            except ValueError:
                pass

    return amount, units, recipient


def execute_command(username, text):
    commands = command_parser(text)
    if not commands:
        return False

    action = commands[0]
    amount, units, recipient = _extract_args(commands[1:])

    if amount is None or amount <= 0:
        return False

    unit = units[0] if units else None

    if action in ("send", "transfer"):
        if not recipient or not unit:
            return False
        if unit in CRYPTO_ASSETS:
            return crypto_transfers.send_crypto(username, recipient, unit, amount)
        return transfer.transfer_funds(username, recipient, amount, unit)

    if action == "deposit" and unit and unit in FIAT_CURRENCIES:
        return deposit.deposit(username, amount, unit)

    if action == "withdraw" and unit and unit in FIAT_CURRENCIES:
        return withdrawal.withdrawal(username, amount, unit)

    if action == "stake" and unit in CRYPTO_ASSETS:
        return staking.stake_crypto(username, unit, amount)

    if action == "unstake" and unit in CRYPTO_ASSETS:
        return staking.unstake_crypto(username, unit, amount)

    if action == "save" and unit in FIAT_CURRENCIES:
        return savings.deposit_to_savings(username, amount, unit)

    if action == "borrow":
        return loans.request_loan(username, amount)

    if action == "payback":
        return loans.payback(username, int(amount) - 1)

    if action == "redeem":
        return points.redeem_points(username, int(amount))

    if action == "convert" and len(units) >= 2:
        src, dst = units[0], units[1]
        if src in FIAT_CURRENCIES and dst in CRYPTO_ASSETS:
            return conversion.convert_fiat_to_crypto(username, amount, src, dst)
        if src in CRYPTO_ASSETS and dst in FIAT_CURRENCIES:
            return conversion.convert_crypto_to_fiat(username, amount, src, dst)

    return False
