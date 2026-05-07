import sqlite3
import pandas as pd
import os
from datetime import datetime, timedelta
from utils.logger import logger

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'database', 'governance.db')

def init_enterprise_db():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Check if we need to migrate (old schema had 5 columns in audit_runs)
        cursor.execute("PRAGMA table_info(audit_runs)")
        cols = cursor.fetchall()
        if cols and len(cols) < 7:
            logger.info("Outdated schema detected. Rebuilding database for realism.")
            cursor.execute("DROP TABLE IF EXISTS validation_results")
            cursor.execute("DROP TABLE IF EXISTS issue_registry")
            cursor.execute("DROP TABLE IF EXISTS audit_runs")
            cursor.execute("DROP TABLE IF EXISTS datasets")

        cursor.execute('CREATE TABLE IF NOT EXISTS datasets (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL UNIQUE, owner TEXT, domain TEXT, source_system TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)')
        
        # Enhanced Audit Runs Schema
        cursor.execute('''CREATE TABLE IF NOT EXISTS audit_runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            dataset_id INTEGER, 
            total_rows INTEGER, 
            dq_score REAL, 
            run_date TIMESTAMP,
            steward_owner TEXT,
            governance_notes TEXT,
            FOREIGN KEY (dataset_id) REFERENCES datasets(id))''')
            
        cursor.execute('CREATE TABLE IF NOT EXISTS validation_results (id INTEGER PRIMARY KEY AUTOINCREMENT, run_id INTEGER, rule_name TEXT, severity TEXT, failure_count INTEGER, FOREIGN KEY (run_id) REFERENCES audit_runs(id))')
        cursor.execute('CREATE TABLE IF NOT EXISTS issue_registry (id INTEGER PRIMARY KEY AUTOINCREMENT, run_id INTEGER, column_name TEXT, issue_type TEXT, sample_value TEXT, FOREIGN KEY (run_id) REFERENCES audit_runs(id))')
        
        cursor.execute("SELECT COUNT(*) FROM audit_runs")
        if cursor.fetchone()[0] == 0:
            seed_simulated_data(cursor)
        conn.commit()
    except Exception as e:
        logger.error(f"DB Init Error: {e}")
    finally:
        conn.close()

def seed_simulated_data(cursor):
    """Seeds authentic institutional governance history (Jan - Jun)."""
    cursor.execute("INSERT INTO datasets (name, owner, domain, source_system) VALUES (?, ?, ?, ?)", 
                  ("Workforce_Master_HCM.csv", "Sarah Chen", "HCM & Compliance", "SAP SuccessFactors"))
    ds_id = cursor.lastrowid
    
    # 6-Month Timeline (January to June)
    # Non-linear evolution with regressions and milestones
    # Scores: 68.4 -> 74.2 -> 71.8 (regression) -> 82.5 -> 88.3 -> 94.2
    milestones = [
        (68.4, 1420, "2026-01-15 09:15:00", "S. Chen", "Initial Ingestion - Baseline assessment of legacy records."),
        (74.2, 1425, "2026-02-12 11:30:00", "S. Chen", "Phase 1 remediation: Duplicate Identity cleanup complete."),
        (71.8, 1432, "2026-03-10 14:45:00", "M. Ross", "Regression: Schema mismatch in regional bulk-import batch."),
        (82.5, 1428, "2026-04-05 10:20:00", "M. Ross", "Enforcement: Automated stewardship mapping rollout applied."),
        (88.1, 1435, "2026-05-18 16:10:00", "D. Kumar", "Compliance Pass: Institutional salary band normalization."),
        (94.2, 1440, "2026-06-02 08:30:00", "D. Kumar", "Operational Maturity: Final governance stabilization cycle.")
    ]
    
    for score, rows, run_date, steward, note in milestones:
        cursor.execute('''INSERT INTO audit_runs (dataset_id, total_rows, dq_score, run_date, steward_owner, governance_notes) 
                         VALUES (?, ?, ?, ?, ?, ?)''', (ds_id, rows, score, run_date, steward, note))

def log_audit_run(dataset_id, total_rows, dq_score, validation_stats, issues, steward="S. Chen", notes="Standard validation cycle"):
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        run_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute('''INSERT INTO audit_runs (dataset_id, total_rows, dq_score, run_date, steward_owner, governance_notes) 
                         VALUES (?, ?, ?, ?, ?, ?)''', (dataset_id, total_rows, dq_score, run_date, steward, notes))
        run_id = cursor.lastrowid
        for stat in validation_stats:
            cursor.execute('INSERT INTO validation_results (run_id, rule_name, severity, failure_count) VALUES (?, ?, ?, ?)', (run_id, stat['Control'], stat['Severity'], stat['Failures']))
        for issue in issues[:20]:
            cursor.execute('INSERT INTO issue_registry (run_id, column_name, issue_type, sample_value) VALUES (?, ?, ?, ?)', (run_id, issue['column'], issue['type'], str(issue['sample'])))
        conn.commit()
        return run_id
    except Exception as e:
        logger.error(f"Log Error: {e}")
        return None
    finally:
        conn.close()

def get_enterprise_history():
    try:
        conn = sqlite3.connect(DB_PATH)
        # Ensure name column exists in datasets
        query = '''SELECT d.name, r.steward_owner as "Steward", d.domain, r.dq_score as "Score (%)", 
                          r.run_date as "Timestamp", r.total_rows as "Records", r.governance_notes as "Governance Notes"
                   FROM datasets d 
                   JOIN audit_runs r ON d.id = r.dataset_id 
                   ORDER BY r.run_date DESC'''
        return pd.read_sql_query(query, conn)
    except:
        return pd.DataFrame()
    finally:
        conn.close()

def register_dataset(name, owner="Sarah Chen", domain="HR", source="Workday"):
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute('INSERT OR IGNORE INTO datasets (name, owner, domain, source_system) VALUES (?, ?, ?, ?)', (name, owner, domain, source))
        conn.commit()
        cursor.execute("SELECT id FROM datasets WHERE name = ?", (name,))
        res = cursor.fetchone()
        return res[0] if res else None
    finally:
        conn.close()
