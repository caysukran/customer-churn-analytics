<div align="center">

# 📉 Customer Churn & RFM Warehouse Analytics
### SQL Star-Schema Segmentation, Churn Probability Scoring & Retention ROI Engine
*Müşteri Kayıp (Churn) Tahmini, RFM Segmentasyonu ve CRM Yatırım Getirisi (ROI) Analitiği*

<p align="center">
  <img src="https://img.shields.io/badge/PYTHON-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/WAREHOUSE-POSTGRESQL_WINDOW_SQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="SQL" />
  <img src="https://img.shields.io/badge/ANALYTICS-RFM_%26_RETENTION_ROI-8B5CF6?style=for-the-badge" alt="Analytics" />
  <img src="https://img.shields.io/badge/LICENSE-MIT-10B981?style=for-the-badge" alt="MIT License" />
</p>

<img src="assets/churn-matrix.svg" width="100%" alt="RFM & Churn Risk Executive Summary" />

</div>

---

## 🎯 Business Context / İş Problemi ve YBS Yaklaşımı

**🇬🇧 English:**  
Predicting churn without quantifying **financial exposure** and **intervention ROI** fails to drive executive action. This repository bridges **SQL Data Warehousing (`NTILE` RFM window functions)** with a **Python Logistic Risk & ROI Pipeline** that prioritizes high-ARR B2B accounts before contract cancellation.

**🇹🇷 Türkçe:**  
Yönetim Bilişim Sistemleri'nde (YBS) veri analitiğinin temel amacı yalnızca müşteri kayıp olasılığını hesaplamak değil, **hangi müşteriye ne kadar CRM bütçesi ayrıldığında ne kadar net gelir kurtarılacağını (Retention ROI)** ortaya koymaktır. Bu proje, **SQL Veri Ambarı pencere fonksiyonları (`NTILE(5)`)** ile **Python tabanlı Churn Skorlama ve Yatırım Getirisi (ROI)** hattını birleştirir.

---

## 🏗️ Data & Decision Pipeline / Veri Hattı Mimarisi

```mermaid
flowchart LR
    A["Star-Schema Tables<br/>(dim_customers · fact_transactions)"] --> B["ANSI / PostgreSQL CTEs<br/>(NTILE(5) R-F-M Quintiles)"]
    B --> C["Python Churn Scorer<br/>(Recency + Usage Drop + Tickets)"]
    C --> D["Actionable CRM Segments<br/>& Net Retention ROI Report"]
```

---

## 📁 Repository Structure / Dosya Yapısı

```text
customer-churn-analytics/
├── assets/
│   └── churn-matrix.svg          # Executive RFM & ARR exposure summary chart
├── data/
│   └── sample_customers.csv      # B2B account telemetry & usage-drop dataset
├── sql/
│   └── rfm_warehouse_queries.sql # Analytical SQL CTEs & NTILE(5) RFM classification
├── src/
│   └── churn_rfm_pipeline.py     # Zero-dependency Python churn scorer & ROI calculator
├── LICENSE
└── README.md
```

---

## 🚀 Quick Start / Çalıştırma

```bash
git clone https://github.com/caysukran/customer-churn-analytics.git
cd customer-churn-analytics
python src/churn_rfm_pipeline.py
```

---

## 👩‍💻 Author / Geliştirici

**Şükran Çay** — Management Information Systems (MIS) · [@caysukran](https://github.com/caysukran)
