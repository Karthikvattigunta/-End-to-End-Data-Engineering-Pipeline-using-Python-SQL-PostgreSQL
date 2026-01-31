
# End-to-End Data Engineering Pipeline using Python & SQL

## 📌 Project Overview
This project demonstrates a complete **End-to-End ETL (Extract, Transform, Load) pipeline** using Python and PostgreSQL.  
The pipeline extracts real-time weather data from a public API, transforms and cleans the data using Pandas, and loads it into a PostgreSQL database for analytics.

This project is designed to showcase **core data engineering skills** expected by recruiters.

---

## 🏗 Architecture
```
Public Weather API
        |
        v
Python (Requests)
        |
        v
Pandas (Data Cleaning & Transformation)
        |
        v
PostgreSQL (Data Storage)
        |
        v
SQL Analytics Queries
```

---

## 🛠 Tech Stack
- **Python**
- **Pandas**
- **Requests**
- **PostgreSQL**
- **SQL**
- **Logging**
- **Cron (optional scheduling)**

---

## 📂 Project Structure
```
etl_weather_pipeline/
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── config.py
│
├── sql/
│   ├── schema.sql
│   └── analytics.sql
│
├── logs/
│   └── etl.log
│
├── requirements.txt
├── main.py
└── README.md
```

---

## 🔄 ETL Workflow

### 1️⃣ Extract
- Fetches real-time weather data from a **public weather API**
- Handles API errors and logs extraction status

### 2️⃣ Transform
- Cleans missing values
- Normalizes JSON data into tabular format
- Converts timestamps
- Prepares data for loading

### 3️⃣ Load
- Loads processed data into PostgreSQL
- Uses structured schema and SQL inserts

---

## 🗄 Database Schema
```sql
CREATE TABLE weather_data (
    id SERIAL PRIMARY KEY,
    city VARCHAR(50),
    temperature_celsius FLOAT,
    humidity INT,
    weather_description TEXT,
    ingestion_time TIMESTAMP
);
```

---

## 📊 SQL Analytics Examples

### Average Temperature Per City
```sql
SELECT
  city,
  ROUND(AVG(temperature_celsius), 2) AS avg_temperature
FROM weather_data
GROUP BY city;
```

### Latest Weather Record
```sql
SELECT *
FROM weather_data
ORDER BY ingestion_time DESC
LIMIT 1;
```

---

## ▶️ How to Run the Project

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Create database and table
```bash
psql -U postgres -d etl_db -f sql/schema.sql
```

### 3. Run ETL pipeline
```bash
python main.py
```

---

## 📈 Key Learnings
- Built a real-world ETL pipeline
- Worked with public APIs
- Performed data cleaning using Pandas
- Designed relational database schema
- Wrote SQL analytics queries
- Implemented logging and error handling

---

## 🚀 Future Enhancements
- Incremental loading
- Apache Airflow orchestration
- Dockerization
- Data validation checks
- BI dashboard integration (Power BI / Tableau)

---

## 👤 Author
Venkata Karthik Vattigunta
