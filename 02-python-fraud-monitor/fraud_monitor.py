from dataclasses import dataclass
from datetime import datetime, timedelta
import csv

@dataclass
class Transaction:
    transaction_id: str
    account: str
    amount: float
    timestamp: datetime
    merchant: str

def risk_score(tx, recent):
    score = 50 if tx.amount >= 10000 else 0
    similar = [x for x in recent if x.account == tx.account and x.transaction_id != tx.transaction_id and abs(x.timestamp - tx.timestamp) <= timedelta(minutes=10)]
    if len(similar) >= 2: score += 30
    if tx.merchant.lower() in {"unknown merchant", "high-risk merchant"}: score += 20
    return min(score, 100)

def main():
    transactions = [
        Transaction("TX001", "ACC1001", 1200, datetime(2026,8,19,9,0), "Grocery"),
        Transaction("TX002", "ACC1001", 15000, datetime(2026,8,19,9,3), "Electronics"),
        Transaction("TX003", "ACC1001", 14000, datetime(2026,8,19,9,6), "Unknown Merchant"),
        Transaction("TX004", "ACC1002", 800, datetime(2026,8,19,10,0), "Fuel"),
    ]
    flagged = [(tx, risk_score(tx, transactions)) for tx in transactions if risk_score(tx, transactions) >= 50]
    with open("flagged_transactions.csv", "w", newline="") as file:
        writer = csv.writer(file); writer.writerow(["transaction_id","account","amount","risk_score","merchant"])
        for tx, score in flagged: writer.writerow([tx.transaction_id, tx.account, tx.amount, score, tx.merchant])
    print(f"Analysed {len(transactions)} transactions. Flagged {len(flagged)} suspicious transactions.")
    for tx, score in flagged: print(f"{tx.transaction_id}: risk={score}/100, amount=R{tx.amount:.2f}")

if __name__ == "__main__": main()
