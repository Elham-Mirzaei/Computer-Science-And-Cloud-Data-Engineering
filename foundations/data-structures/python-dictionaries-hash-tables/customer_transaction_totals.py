transactions = [
    {"customer_id": 101, "amount": 50},
    {"customer_id": 102, "amount": 80},
    {"customer_id": 101, "amount": 30},
    {"customer_id": 103, "amount": 100},
    {"customer_id": 102, "amount": 20}
]

def get_transactions_amount(transactions):
    transactions_amount = {}
    for transaction in transactions:
        customer_id = transaction["customer_id"]
        amount = transaction["amount"]
        if customer_id in transactions_amount:
            transactions_amount[customer_id] += amount
        else:
            transactions_amount[transaction["customer_id"]] = transaction["amount"]
    return transactions_amount

print(get_transactions_amount(transactions))
