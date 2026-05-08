from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional

@dataclass
class Transaction:
    type: str  # 'Received' or 'Sent'
    person_name: str
    reason: str
    category: str
    amount: float
    date: str  # YYYY-MM-DD
    timestamp: str  # ISO format string for exact creation/update time
    id: Optional[int] = None
