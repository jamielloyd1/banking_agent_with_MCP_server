ACCOUNTS = {
    "123456": {
        "account_type": "Current Account",
        "balance": 5420.75,
        "currency": "GBP",
        "status": "Active",
        "card_status": "Active"
    },
    "1234567": {
        "account_type": "Current Account",
        "balance": 1250.00,
        "currency": "GBP",
        "status": "Active",
        "card_status": "Blocked"
    }
}

TRANSACTIONS = {
    "123456": [
        {
            "date": "2026-01-22",
            "description": "Amazon UK",
            "amount": -45.99,
            "category": "Shopping",
            "country": "UK",
            "flagged": False
        },
        {
            "date": "2026-01-21",
            "description": "Starbucks",
            "amount": -4.50,
            "category": "Dining",
            "country": "UK",
            "flagged": False
        },
        {
            "date": "2026-01-20",
            "description": "AliExpress",
            "amount": -120.00,
            "category": "Shopping",
            "country": "China",
            "flagged": True
        },
        {
            "date": "2026-01-19",
            "description": "Flight Booking",
            "amount": -850.00,
            "category": "Travel",
            "country": "UK",
            "flagged": False
        },
        {
            "date": "2026-01-18",
            "description": "Tesco Stores",
            "amount": -54.20,
            "category": "Groceries",
            "country": "UK",
            "flagged": False
        },
        {
            "date": "2026-01-17",
            "description": "Salary",
            "amount": 2400.00,
            "category": "Income",
            "country": "UK",
            "flagged": False
        },
        {
            "date": "2026-01-16",
            "description": "ATM Withdrawal",
            "amount": -200.00,
            "category": "Cash",
            "country": "Spain",
            "flagged": False
        },
        {
            "date": "2026-01-15",
            "description": "Hotel Barcelona",
            "amount": -320.00,
            "category": "Travel",
            "country": "Spain",
            "flagged": False
        }
    ],
    "1234567": [
        {
            "date": "2026-01-22",
            "description": "Online Casino Bet",
            "amount": -500.00,
            "category": "Gambling",
            "country": "Malta",
            "flagged": True
        },
        {
            "date": "2026-01-22",
            "description": "Wire Transfer Unknown",
            "amount": -3000.00,
            "category": "Transfer",
            "country": "Nigeria",
            "flagged": True
        },
        {
            "date": "2026-01-22",
            "description": "Crypto Exchange Purchase",
            "amount": -2500.00,
            "category": "Investment",
            "country": "Luxembourg",
            "flagged": True
        },
        {
            "date": "2026-01-21",
            "description": "Multiple ATM Withdrawals",
            "amount": -1500.00,
            "category": "Cash",
            "country": "Bulgaria",
            "flagged": True
        },
        {
            "date": "2026-01-20",
            "description": "Salary",
            "amount": 1800.00,
            "category": "Income",
            "country": "UK",
            "flagged": False
        }
    ]
}

FEES = {
    "overseas_card_purchase": {
        "percentage": 2.75,
        "description": "Overseas card purchase fee"
    },
    "atm_withdrawal": {
        "fixed": 1.50,
        "percentage": 3.0,
        "description": "International ATM withdrawal fee"
    },
    "currency_conversion": {
        "percentage": 1.5,
        "description": "Currency conversion fee"
    }
}

CARD_BLOCKS = {
    "123456": [],
    "1234567": [
        "Suspicious transaction pattern detected",
        "Multiple high-value transfers to high-risk countries",
        "Rapid geographical dispersion of transactions (Bulgaria, Nigeria, Malta within 24 hours)",
        "Potential fraud indicators detected"
    ]
}

SUSPICIOUS_PATTERNS = {
    "multiple_high_value_transactions_per_day": 3,
    "unusual_country": False,
    "large_single_transaction": 1000,
    "rapid_geographical_changes": True
}
