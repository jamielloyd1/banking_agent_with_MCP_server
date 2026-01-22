from mcp.server.fastmcp import FastMCP
from data import ACCOUNTS, TRANSACTIONS, FEES, CARD_BLOCKS, SUSPICIOUS_PATTERNS
from datetime import datetime, timedelta

mcp = FastMCP("Banking MCP Demo")

@mcp.tool()
def get_account_summary(account_id: str):
    """
    Get a high-level summary of the bank account.
    """
    if account_id not in ACCOUNTS:
        return {"error": "Account not found"}
    
    account = ACCOUNTS[account_id]
    return{
        "account_id": account_id,
        **account
    }


@mcp.tool()
def get_recent_transactions(account_id: str, limit: int = 5):
    """
    Get recent transactions for this account
    """
    if account_id not in TRANSACTIONS:
        return {"error": "No transactions found for the account. Please check account ID"}
    
    return TRANSACTIONS[account_id][:limit]


@mcp.tool()
def check_transaction_policy(amount: float, country: str, account_type: str):
    """
    Check if a transaction is allowed under bank policy
    """
    if amount > 10000 and country != "UK":
        return{
            "allowed": False,
            "reason": "Transactions over £10,000 to non-UK accounts require manual review."
        }
    
    return{
        "allowed": True,
        "reason": "Transaction is within policy limits."
    }


@mcp.tool()
def get_spending_last_week(account_id: str):
    """
    Calculate total spending for the last 7 days
    """
    if account_id not in TRANSACTIONS:
        return {"error": "Account not found"}
    
    today = datetime.strptime("2026-01-22", "%Y-%m-%d")
    week_ago = today - timedelta(days=7)
    
    transactions = TRANSACTIONS[account_id]
    week_spending = []
    total = 0
    
    for tx in transactions:
        tx_date = datetime.strptime(tx["date"], "%Y-%m-%d")
        if week_ago <= tx_date <= today and tx["amount"] < 0:
            week_spending.append(tx)
            total += abs(tx["amount"])
    
    return {
        "period": f"{week_ago.strftime('%Y-%m-%d')} to {today.strftime('%Y-%m-%d')}",
        "total_spending": total,
        "transactions": week_spending,
        "transaction_count": len(week_spending)
    }


@mcp.tool()
def get_overseas_fees(account_id: str):
    """
    Get information about fees that apply to overseas spending
    """
    if account_id not in ACCOUNTS:
        return {"error": "Account not found"}
    
    return {
        "fees": FEES,
        "summary": "Overseas transactions incur a 2.75% card purchase fee plus 1.5% currency conversion fee. International ATM withdrawals have a £1.50 fixed fee plus 3% of amount."
    }


@mcp.tool()
def detect_suspicious_transactions(account_id: str):
    """
    Identify potentially suspicious transactions based on patterns
    """
    if account_id not in TRANSACTIONS:
        return {"error": "Account not found"}
    
    transactions = TRANSACTIONS[account_id]
    suspicious = []
    
    for tx in transactions:
        if tx.get("flagged", False):
            suspicious.append({
                "date": tx["date"],
                "description": tx["description"],
                "amount": abs(tx["amount"]),
                "country": tx.get("country", "Unknown"),
                "reason": "Flagged as unusual activity"
            })
    
    # Check for large transactions
    for tx in transactions:
        if abs(tx["amount"]) > SUSPICIOUS_PATTERNS["large_single_transaction"]:
            suspicious.append({
                "date": tx["date"],
                "description": tx["description"],
                "amount": abs(tx["amount"]),
                "country": tx.get("country", "Unknown"),
                "reason": "Large transaction amount"
            })
    
    return {
        "account_id": account_id,
        "suspicious_count": len(suspicious),
        "transactions": suspicious,
        "recommendation": "Monitor these transactions. Contact us if you don't recognize any."
    }


@mcp.tool()
def check_card_blocks(account_id: str):
    """
    Check why the card might have been blocked
    """
    if account_id not in ACCOUNTS:
        return {"error": "Account not found"}
    
    blocks = CARD_BLOCKS.get(account_id, [])
    account = ACCOUNTS[account_id]
    
    if not blocks:
        return {
            "card_status": account["card_status"],
            "blocked": False,
            "message": "Card is active and not blocked",
            "reasons": []
        }
    
    return {
        "card_status": account["card_status"],
        "blocked": True,
        "message": "Card has been blocked",
        "reasons": blocks,
        "action": "Contact customer support to unblock your card"
    }


if __name__ == "__main__":
    mcp.run()