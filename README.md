# ⚡ EnergyZero ETL Pipeline

An automated Data Engineering pipeline that extracts real-time energy prices, processes them for business insights, and visualizes price trends.

## 🚀 Overview
This project demonstrates a production-ready ETL (Extract, Transform, Load) workflow using modern data engineering tools. It fetches daily dynamic energy prices from the EnergyZero API to help analyze price fluctuations and identify cost-saving opportunities.

### 🏗️ Tech Stack
* **Orchestration:** Apache Airflow
* **Containerization:** Docker & Docker Compose
* **Data Processing:** Python (Pandas)
* **Storage:** Parquet (Columnar storage for efficiency)
* **Visualization:** Matplotlib

---

## 📊 Pipeline Architecture

The pipeline consists of three main stages orchestrated by Airflow:

1. **Extract:** Python-based ingestion from the EnergyZero API to retrieve raw JSON data.
2. **Transform:** Data cleaning via Pandas, including timestamp normalization and VAT (21%) calculations.
3. **Visualize:** Automated generation of trend line charts for identifying peak and off-peak price periods.

### **Workflow Visualization (Airflow DAG)**
![Airflow DAG](airflow_dag.png)

---

## 📈 Sample Output
Every automated run generates a visual report. Below is an example of the trend chart produced by the `visualize_data` task:

![Energy Price Trend](data/plots/price_chart.png)

---

## 🛠️ Installation & Setup

### **Prerequisites**
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.
* [Git](https://git-scm.com/) installed.

### **Steps to Run**

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/energyzero-etl.git](https://github.com/YOUR_USERNAME/energyzero-etl.git)
   cd energyzero-etl

2. **Spin up the environment:**

Bash

docker-compose up -d
Note: On the first run, the system will download images and install dependencies (approx. 2-3 minutes).

3. **Access the Airflow UI:** Navigate to http://localhost:8080

Username: admin

Password: admin

4. **Trigger the Pipeline:** Locate energyzero_etl_pipeline in the DAG list, toggle it to On, and click the Play button to run.