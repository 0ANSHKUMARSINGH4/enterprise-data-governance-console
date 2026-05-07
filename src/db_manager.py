import sqlite3
import pandas as pd
from datetime import datetime
import os

# Path to the database file
DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'database', 'audit_history.db')

def init_db():
    """Initializes the SQLite database and creates the audit_logs table."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create the audit_logs table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_name TEXT NOT NULL,
            run_date TIMESTAMP NOT NULL,
            total_rows INTEGER,
            null_count INTEGER,
            duplicate_count INTEGER,
            outlier_count INTEGER,
            dq_score REAL,
            status TEXT
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Database initialized successfully.")

def save_audit_result(file_name, total_rows, null_count, duplicate_count, outlier_count, dq_score):
    """Saves a single audit run result to the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    run_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Simple logic for status based on DQ score
    status = "Pass" if dq_score >= 90 else "Review Required" if dq_score >= 75 else "Fail"
    
    cursor.execute('''
        INSERT INTO audit_logs (file_name, run_date, total_rows, null_count, duplicate_count, outlier_count, dq_score, status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (file_name, run_date, total_rows, null_count, duplicate_count, outlier_count, dq_score, status))
    
    conn.commit()
    conn.close()

def get_audit_history():
    """Retrieves all audit history from the database as a Pandas DataFrame."""
    conn = sqlite3.connect(DB_PATH)
    query = "SELECT * FROM audit_logs ORDER BY run_date DESC"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

if __name__ == "__main__":
    # If run directly, initialize the database
    init_db()
