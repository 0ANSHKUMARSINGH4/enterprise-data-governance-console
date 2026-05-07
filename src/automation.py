import os
import pandas as pd
import shutil
from engine import run_dq_checks
from db_manager import save_audit_result, init_db

# Paths
INPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'input')
PROCESSED_DIR = os.path.join(os.path.dirname(__file__), '..', 'processed')

def automate_audit():
    """
    Scans the input directory for CSV files, processes them, 
    logs the results to the database, and moves them to processed.
    """
    init_db()
    
    if not os.path.exists(INPUT_DIR):
        os.makedirs(INPUT_DIR)
    if not os.path.exists(PROCESSED_DIR):
        os.makedirs(PROCESSED_DIR)
        
    files = [f for f in os.listdir(INPUT_DIR) if f.endswith('.csv')]
    
    if not files:
        print("No new files to process in 'input/' folder.")
        return

    print(f"Found {len(files)} file(s). Starting automation...")

    for file_name in files:
        file_path = os.path.join(INPUT_DIR, file_name)
        
        try:
            # 1. Load Data
            df = pd.read_csv(file_path)
            
            # 2. Run Audit
            metrics = run_dq_checks(df)
            
            # 3. Log to DB
            save_audit_result(
                file_name, 
                metrics['total_rows'], 
                metrics['null_count'], 
                metrics['duplicate_count'], 
                metrics['outlier_count'], 
                metrics['dq_score']
            )
            
            # 4. Move to Processed
            shutil.move(file_path, os.path.join(PROCESSED_DIR, file_name))
            print(f"Successfully processed: {file_name} (Score: {metrics['dq_score']}%)")
            
        except Exception as e:
            print(f"Error processing {file_name}: {e}")

if __name__ == "__main__":
    automate_audit()
