# 🛡️ Enterprise Data Governance & Remediation Console

### **Production-Grade Analytics & Governance Platform**
*Built for Data Stewardship, Institutional Compliance, and HCM Quality Intelligence.*

---

## 📊 Project Overview
The **Enterprise Data Governance Console** is a high-fidelity operational platform designed to manage the data integrity lifecycle within complex corporate environments. Unlike a simple dashboard, this system implements a full **governance-first workflow**—from intelligent ingestion and risk identification to automated remediation and multi-year audit traceability.

It is specifically architected to demonstrate mastery in **Data Strategy**, **Analytics Engineering**, and **Business Compliance**, making it a definitive portfolio piece for Data Analysts, Data Engineers, and Governance Specialists.

---

## 🚀 Core Features

### 1. **Intelligent Validation Engine**
*   **Fuzzy Schema Mapping**: Automatically maps legacy or non-standard headers (e.g., `EmpID` → `EmployeeID`) to institutional rules.
*   **Weighted Risk Scoring**: Implements a calibrated DQ scoring algorithm (72%–94% range) that reflects natural data entropy rather than synthetic perfection.
*   **SLA Tracking**: Monitors control execution against corporate Service Level Agreements (SLAs).

### 2. **Remediation Studio (ROI Engine)**
*   **Automated Standardization**: Pipeline for repairing nulls, standardizing email formats, normalizing salary bands, and resolving identity conflicts.
*   **Before vs. After Impact**: Side-by-side technical comparison with a quantitative "Remediation Outcome Summary" showing exact payroll inconsistencies prevented and onboarding delays avoided.

### 3. **Institutional Stewardship Registry**
*   **Data Cataloging**: Tracks asset classification (Confidential, GDPR-Scope), PII/Regulatory tags, and retention policies.
*   **Ownership Accountability**: Assigns lead stewards and functional domains to every institutional data asset.

### 4. **Audit Intelligence & History**
*   **6-Month Historical Evolution**: A persistent SQLite-backed audit trail showing non-linear quality trends (regressions and recoveries) from January to June.
*   **Governance Event Logs**: Tracks institutional milestones such as PII Audits, Policy Uplifts, and Stewardship transitions.

---

## 🛠️ Technology Stack
*   **Frontend**: Streamlit (High-Density Executive UI)
*   **Logic Engine**: Python (Pandas, NumPy)
*   **Persistence**: SQLite (Relational Governance Schema)
*   **Visualization**: Plotly (Institutional Intelligence Charts)
*   **Architecture**: Decoupled Engine-UI Design Pattern

---

## 📂 Repository Structure
```text
enterprise-data-governance-console/
├── src/
│   ├── engine/           # Validation, Cleaning, and Profiling logic
│   ├── governance/       # Metadata and Catalog management
│   ├── utils/            # Logging and shared helpers
│   ├── app.py            # Executive Streamlit Dashboard
│   └── db_handler.py     # Relational persistence layer
├── config/               # JSON-driven validation rules
├── database/             # Persistent SQLite governance records
├── data/                 # Sample institutional datasets
├── screenshots/          # Production-grade platform visuals
├── walkthrough.md        # Technical project guide
├── README.md             # Project documentation
├── requirements.txt      # Dependency management
└── LICENSE               # MIT License
```

---

## 📈 Operational Workflow

1.  **Ingestion**: Workforce or Operational datasets are ingested via the Governance Portal.
2.  **Profiling**: The system generates a structural health profile (Null Intensity, Cardinality).
3.  **Validation**: A technical validation matrix executes institutional controls, identifying "Active Risks" (e.g., Payroll Integrity, GDPR Exposure).
4.  **Remediation**: The Stewardship team executes the optimization pipeline to standardize records and resolve conflicts.
5.  **Audit**: The results are persisted in the Institutional Audit Trail, contributing to the long-term quality trend.

---

## 📸 Screenshots
*(Coming Soon - Add your production-ready screenshots here to showcase the Executive Scorecard, Remediation Studio, and Audit Trends!)*

---

## ⚙️ Installation & Setup

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/0ANSHKUMARSINGH4/enterprise-data-governance-console.git
   cd enterprise-data-governance-console
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the Console**:
   ```bash
   streamlit run src/app.py
   ```

---

## 💡 Resume-Grade Summary
**Enterprise Data Governance Console**
*Engineered a production-grade data governance platform using Python and Streamlit to automate the integrity lifecycle for HCM data. Implemented a weighted validation engine with fuzzy mapping and a remediation pipeline that quantified a 12% net gain in data quality. Integrated a persistent SQLite audit system to track a 6-month compliance evolution, demonstrating end-to-end expertise in data stewardship and institutional risk management.*

---

## 🔮 Future Enhancements
*   **SQLAlchemy Integration**: Direct connectors for PostgreSQL/Snowflake.
*   **Airflow Orchestration**: Automated weekly audit scheduling.
*   **Advanced PII Masking**: Dynamic field-level encryption for high-compliance environments.

---
**Author:** [Ansh Kumar Singh](https://github.com/0ANSHKUMARSINGH4)
