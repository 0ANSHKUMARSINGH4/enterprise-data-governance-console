import os
from datetime import datetime

class ReportGenerator:
    def __init__(self, output_dir='reports'):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

    def generate_summary_report(self, dataset_name, metrics, stats):
        """
        Generates a text-based professional audit report.
        (In a real-world scenario, this could be a PDF using FPDF).
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = os.path.join(self.output_dir, f"AuditReport_{dataset_name}_{timestamp}.txt")
        
        report_content = f"""
============================================================
           DATA QUALITY AUDIT SUMMARY REPORT
============================================================
Generated On: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Dataset Name: {dataset_name}
Overall Score: {metrics['score']}%
------------------------------------------------------------

1. EXECUTIVE SUMMARY
Total Records Processed: {metrics.get('total_rows', 'N/A')}
Total Rule Violations: {sum(s['failures'] for s in stats)}
Health Status: {'PASS' if metrics['score'] > 90 else 'REVIEW REQUIRED'}

2. RULE BREAKDOWN
"""
        for s in stats:
            report_content += f"- {s['rule']} ({s['severity']}): {s['failures']} failures\n"
            
        report_content += """
3. RECOMMENDATIONS
"""
        if metrics['score'] < 80:
            report_content += "- Critical issues detected. Manual intervention required before production use.\n"
        if any(s['severity'] == 'Critical' and s['failures'] > 0 for s in stats):
            report_content += "- Mandatory fields missing. Data source needs verification.\n"
        else:
            report_content += "- Data quality is within acceptable thresholds.\n"
            
        report_content += "\n============================================================"
        
        with open(file_path, 'w') as f:
            f.write(report_content)
            
        return file_path

if __name__ == "__main__":
    rg = ReportGenerator()
    rg.generate_summary_report("SalesData", {"score": 85, "total_rows": 1000}, [{"rule": "Range Check", "severity": "High", "failures": 5}])
    print("Test report generated.")
