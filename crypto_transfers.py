import persistence


def send_crypto(sender, receiver, asset, amount, gas_fee=0.01):
    if sender == receiver:
        return False

    if amount <= 0 or gas_fee < 0:
        return False

    db = persistence.load_db()

    sender_data = db.get(sender)
    receiver_data = db.get(receiver)

    if not sender_data or not receiver_data:
        return False

    sender_wallet = sender_data["wallet"]
    receiver_wallet = receiver_data["wallet"]

    sender_assets = sender_wallet["assets"]
    receiver_assets = receiver_wallet["assets"]

    if asset == "ETH":
        if sender_assets.get("ETH", 0) < (amount + gas_fee):
            return False

    if sender_assets.get("ETH", 0) < gas_fee:
        return False

    if sender_assets.get(asset, 0) < (amount):
        return False

    sender_assets[asset] -= amount
    sender_assets["ETH"] -= gas_fee

    receiver_assets[asset] = receiver_assets.get(asset, 0) + amount

    persistence.record_transaction(
        sender_wallet["transactions"], "transfer_out", amount, "asset", asset
    )
    persistence.record_transaction(
        receiver_wallet["transactions"], "transfer_in", amount, "asset", asset
    )

    persistence.save_db(db)

    return True
