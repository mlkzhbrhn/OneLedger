import datetime
import json

import config

db_file = config.DB_FILE


def load_db():
    with open(db_file, "r") as f:
        return json.load(f)


def save_db(db):
    with open(db_file, "w") as f:
        json.dump(db, f, indent=2)


def record_transaction(transactions, tx_type, amount, unit_key, unit_value):
    transactions.append(
        {
            "id": len(transactions) + 1,
            "type": tx_type,
            "amount": amount,
            unit_key: unit_value,
            "date": datetime.datetime.now().strftime("%Y-%m-%d"),
        }
    )
