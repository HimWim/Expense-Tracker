from typing import List, Optional
from database.db_manager import get_connection
from models.transaction import Transaction

def add_transaction(tx: Transaction) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO transactions (type, person_name, reason, category, amount, date, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (tx.type, tx.person_name, tx.reason, tx.category, tx.amount, tx.date, tx.timestamp))
    conn.commit()
    last_row_id = cursor.lastrowid
    conn.close()
    return last_row_id

def update_transaction(tx: Transaction) -> bool:
    if not tx.id:
        return False
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE transactions
        SET type = ?, person_name = ?, reason = ?, category = ?, amount = ?, date = ?, timestamp = ?
        WHERE id = ?
    ''', (tx.type, tx.person_name, tx.reason, tx.category, tx.amount, tx.date, tx.timestamp, tx.id))
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    return rows_affected > 0

def delete_transaction(tx_id: int) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM transactions WHERE id = ?', (tx_id,))
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    return rows_affected > 0

def get_all_transactions() -> List[Transaction]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM transactions ORDER BY date DESC, id DESC')
    rows = cursor.fetchall()
    conn.close()
    return [
        Transaction(
            id=row['id'],
            type=row['type'],
            person_name=row['person_name'],
            reason=row['reason'],
            category=row['category'],
            amount=row['amount'],
            date=row['date'],
            timestamp=row['timestamp']
        ) for row in rows
    ]

def get_transaction_by_id(tx_id: int) -> Optional[Transaction]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM transactions WHERE id = ?', (tx_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Transaction(
            id=row['id'],
            type=row['type'],
            person_name=row['person_name'],
            reason=row['reason'],
            category=row['category'],
            amount=row['amount'],
            date=row['date'],
            timestamp=row['timestamp']
        )
    return None
