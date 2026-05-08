from typing import List, Dict, Any
from models.transaction import Transaction
from datetime import date
from collections import defaultdict

class AnalyticsService:
    @staticmethod
    def get_dashboard_metrics(transactions: List[Transaction]) -> Dict[str, Any]:
        total_sent = sum(t.amount for t in transactions if t.type == "Sent")
        total_received = sum(t.amount for t in transactions if t.type == "Received")
        net_balance = total_received - total_sent
        
        highest_expense = max((t.amount for t in transactions if t.type == "Sent"), default=0.0)
        highest_received = max((t.amount for t in transactions if t.type == "Received"), default=0.0)
        
        today = date.today()
        this_month_txs = [t for t in transactions if date.fromisoformat(t.date).replace(day=1) == today.replace(day=1)]
        monthly_sent = sum(t.amount for t in this_month_txs if t.type == "Sent")
        monthly_received = sum(t.amount for t in this_month_txs if t.type == "Received")
        
        return {
            "total_sent": total_sent,
            "total_received": total_received,
            "net_balance": net_balance,
            "monthly_sent": monthly_sent,
            "monthly_received": monthly_received,
            "highest_expense": highest_expense,
            "highest_received": highest_received
        }

    @staticmethod
    def get_expenses_by_category(transactions: List[Transaction]) -> Dict[str, float]:
        categories = defaultdict(float)
        for t in transactions:
            if t.type == "Sent":
                categories[t.category] += t.amount
        return dict(categories)

    @staticmethod
    def get_monthly_trends(transactions: List[Transaction]) -> Dict[str, Dict[str, float]]:
        # Returns format: {"YYYY-MM": {"Received": X, "Sent": Y}}
        trends = defaultdict(lambda: {"Received": 0.0, "Sent": 0.0})
        for t in transactions:
            month_key = t.date[:7] # YYYY-MM
            trends[month_key][t.type] += t.amount
        
        # Sort by month
        sorted_trends = dict(sorted(trends.items()))
        # Get last 6 months max
        if len(sorted_trends) > 6:
            sorted_trends = dict(list(sorted_trends.items())[-6:])
        return sorted_trends
