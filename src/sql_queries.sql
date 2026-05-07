-- Data Quality Auditor - Reference SQL Queries
-- Use these to demonstrate your SQL knowledge during interviews!

-- 1. Initialize the Audit Logs Table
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
);

-- 2. View Recent Audit History
-- Useful for checking the latest data health runs.
SELECT file_name, dq_score, status, run_date 
FROM audit_logs 
ORDER BY run_date DESC 
LIMIT 10;

-- 3. Aggregated Performance Metrics
-- Calculate the average data quality score across all datasets.
SELECT 
    COUNT(*) as total_audits,
    AVG(dq_score) as average_system_score,
    SUM(null_count) as total_nulls_found
FROM audit_logs;

-- 4. Identify Problematic Datasets
-- Find datasets that have a score below 80%.
SELECT file_name, dq_score, status 
FROM audit_logs 
WHERE dq_score < 80 
ORDER BY dq_score ASC;

-- 5. Trend Analysis
-- How has the quality of a specific file changed over time?
SELECT run_date, dq_score 
FROM audit_logs 
WHERE file_name = 'sales_data.csv' 
ORDER BY run_date ASC;
