from typing import List, Dict, Any, Optional
from datetime import datetime, date, timedelta
from models.transaction import Transaction
from database import queries

class TransactionService:
    @staticmethod
    def add_transaction(type: str, person_name: str, reason: str, category: str, amount: float, date_str: str) -> int:
        tx = Transaction(
            type=type,
            person_name=person_name,
            reason=reason,
            category=category,
            amount=amount,
            date=date_str,
            timestamp=datetime.now().isoformat()
        )
        return queries.add_transaction(tx)

    @staticmethod
    def update_transaction(tx_id: int, type: str, person_name: str, reason: str, category: str, amount: float, date_str: str) -> bool:
        tx = Transaction(
            id=tx_id,
            type=type,
            person_name=person_name,
            reason=reason,
            category=category,
            amount=amount,
            date=date_str,
            timestamp=datetime.now().isoformat()
        )
        return queries.update_transaction(tx)

    @staticmethod
    def delete_transaction(tx_id: int) -> bool:
        return queries.delete_transaction(tx_id)

    @staticmethod
    def get_all_transactions() -> List[Transaction]:
        return queries.get_all_transactions()

    @staticmethod
    def filter_transactions(
        transactions: List[Transaction], 
        time_filter: str = "All Time", 
        type_filter: str = "All", 
        search_query: str = "",
        start_date: str = "",
        end_date: str = ""
    ) -> List[Transaction]:
        
        filtered = transactions
        
        # Apply Time Filter
        today = date.today()
        if time_filter == "Today":
            filtered = [t for t in filtered if t.date == today.isoformat()]
        elif time_filter == "This Week":
            start_of_week = today - timedelta(days=today.weekday())
            filtered = [t for t in filtered if date.fromisoformat(t.date) >= start_of_week]
        elif time_filter == "This Month":
            filtered = [t for t in filtered if date.fromisoformat(t.date).replace(day=1) == today.replace(day=1)]
        elif time_filter == "This Year":
            filtered = [t for t in filtered if date.fromisoformat(t.date).year == today.year]
        elif time_filter == "Custom Range" and start_date and end_date:
            try:
                s_date = date.fromisoformat(start_date)
                e_date = date.fromisoformat(end_date)
                filtered = [t for t in filtered if s_date <= date.fromisoformat(t.date) <= e_date]
            except ValueError:
                pass
            
        # Apply Type Filter
        if type_filter != "All":
            filtered = [t for t in filtered if t.type == type_filter]
            
        # Apply Search Query
        if search_query:
            q = search_query.lower()
            filtered = [
                t for t in filtered 
                if q in t.person_name.lower() 
                or q in (t.reason or "").lower() 
                or q in t.category.lower()
            ]
            
        return filtered
