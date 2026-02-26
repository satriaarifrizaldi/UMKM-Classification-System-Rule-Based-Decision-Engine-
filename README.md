# 🏢 UMKM Classification System (Rule-Based Decision Engine)

A Python-based business classification system that automatically categorizes UMKM (Micro, Small & Medium Enterprises) using multi-factor decision logic.

This project simulates a simple **Decision Support System (DSS)** for business tier classification based on:

* Annual Revenue
* Number of Employees
* Business Age

---

## 📊 Classification Logic

The system applies rule-based decision logic:

### 🥇 Premium Business

* Revenue > 500 million IDR
  OR
* Revenue > 300 million IDR AND Employees ≥ 20

### 🥈 Medium Business

* Revenue between 50–500 million IDR
  AND Employees ≥ 5
  AND Business Age ≥ 2 years

### 🥉 Small Business

* All other cases (default classification)

---

## 🧠 Features

✅ Multi-factor decision making
✅ Rule-based classification engine
✅ Currency parsing (supports: `35000000`, `35.000.000`, `Rp35.000.000`)
✅ Clean terminal table output
✅ Automatic statistics summary
✅ Defensive programming (error handling)

---

## 📂 Project Structure

```
umkm-classification-system/
│
├── main.py
├── data_umkm.csv
└── README.md
```

---

## 📄 CSV Format

The input file must follow this structure:

```csv
Nama Usaha,Pendapatan,Karyawan,Lama Usaha
Warung Sederhana,35000000,3,1
Kopi Nusantara,125000000,10,4
Butik Anggun,510000000,25,7
```

---

## ▶ How to Run

Make sure Python 3 is installed.

```bash
python main.py
```

---

## 🖥 Example Output

```
=== UMKM Classification Table ===

Nama Usaha               Pendapatan           Karyawan   Lama Usaha   Kategori
------------------------------------------------------------------------------------------
Warung Sederhana         Rp35.000.000         3          1            Small Business
Kopi Nusantara           Rp125.000.000        10         4            Medium Business
Butik Anggun             Rp510.000.000        25         7            Premium
```

### 📈 Statistics

```
Premium: 5
Medium Business: 6
Small Business: 4
```

---

## 🔎 Technical Concepts Used

* Object-Oriented Programming (OOP)
* Static Method Classification
* Conditional Logic (Nested Rules)
* CSV File Processing
* Data Cleaning & Currency Parsing
* Table Formatting
* Statistical Counting (collections.Counter)

---

## 🎯 Project Purpose

This project demonstrates:

* Business logic modeling
* Rule-based classification systems
* Data processing using Python
* Clean terminal data presentation

It can be extended into:

* A Data Analytics dashboard
* A Flask-based web application
* A Scoring Model (Weighted Decision System)
* Integration with database systems

---

## 🚀 Future Improvements

* Add ranking system
* Add weighted scoring model
* Export classified results to new CSV file
* Add visualization (matplotlib)
* Convert to Web App (Flask / FastAPI)

---

## 👨‍💻 Author

Built as part of Python Fundamental & Business Logic practice.

---

⭐ If you found this useful, feel free to fork and improve it!
