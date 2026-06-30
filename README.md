# 📡 Cloud API Extraction & Analytics Pipeline

An end-to-end data integration pipeline that automates remote REST API ingestion, implements deep Python JSON extraction, stages records into an embedded DuckDB columnar analytics warehouse, and applies SQL modeling to generate account classification marts.

🔗 **[Click Here to View the Live Interactive Dashboard](https://prem-analytics-cloud-api-extraction-pipeline.streamlit.app/)** *(Update this URL once your app finishes deploying!)*

---

## 🛠️ Tech Stack & Architecture
* **Ingestion Source:** Remote Public REST API (`JSONPlaceholder`)
* **Data Transport Layer:** Python HTTP Core Engine (`requests`)
* **Data Warehouse Storage:** DuckDB (Columnar analytical warehouse backend)
* **Transformation Modeling:** Embedded SQL Domain Parsing & Conditional Logic
* **Visualization Layer:** Streamlit Cloud User Interface

---

## 🧠 Core Engineering Concept: REST API Ingestion & Structuring
Modern enterprise applications rely on pulling clean data segments from third-party vendor APIs. This pipeline establishes network validation parameters, unpacks layered dictionary JSON strings into high-performance structures, isolates anomalies, and formats downstream analytical data marts entirely at the relational query layer to maximize execution speeds.