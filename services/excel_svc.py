import pandas as pd
import os
from typing import List
from models.transaction import Transaction
from database import queries
from datetime import datetime

class ExcelService:
    @staticmethod
    def export_to_excel(transactions: List[Transaction], filepath: str) -> bool:
        try:
            data = [{
                "ID": t.id,
                "Type": t.type,
                "Person Name": t.person_name,
                "Reason": t.reason,
                "Category": t.category,
                "Amount": t.amount,
                "Date": t.date,
                "Timestamp": t.timestamp
            } for t in transactions]
            
            df = pd.DataFrame(data)
            df.to_excel(filepath, index=False)
            return True
        except Exception as e:
            print(f"Export error: {e}")
            return False

    @staticmethod
    def import_from_excel(filepath: str) -> int:
        """Imports data from excel and saves to db. Returns number of rows imported."""
        try:
            df = pd.read_excel(filepath)
            imported_count = 0
            for index, row in df.iterrows():
                # Basic validation
                if pd.isna(row.get('Type')) or pd.isna(row.get('Amount')):
                    continue
                
                tx = Transaction(
                    type=str(row['Type']),
                    person_name=str(row.get('Person Name', '')),
                    reason=str(row.get('Reason', '')),
                    category=str(row.get('Category', 'Others')),
                    amount=float(row['Amount']),
                    date=str(row.get('Date', datetime.now().date().isoformat())),
                    timestamp=str(row.get('Timestamp', datetime.now().isoformat()))
                )
                queries.add_transaction(tx)
                imported_count += 1
            return imported_count
        except Exception as e:
            print(f"Import error: {e}")
            return -1
