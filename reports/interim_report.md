# SE307-33 — Interim Project Report

**Course:** SE307 Programming with Python  
**Student:** Hasan Yunus Zengin · **Student number:** 240201038  
**GitHub:** @Hasanyunuszengin · **Repository:** https://github.com/HasanYunusZengin/pharmacy-stock-and-expiry-date  
**Project mode:** Individual · **Level:** Basic  
**Prepared for the project file:** 14 December 2026

## 1. Project aim and progress summary

The project topic is **Pharmacy Stock and Expiry Tracker (synthetic data)**. The aim is to create a small Python program that maintains medicine inventory records and helps identify low-stock and expired or soon-to-expire items. The work in this package includes a terminal menu, reusable inventory-management logic, CSV persistence, synthetic example records, unit tests and a course-structured notebook.

This report is included as the interim-report document in the final project package. It is a retrospective summary prepared with the completed package; it must not be represented as an on-time Week 10 upload if it was not submitted then.

## 2. What works

The terminal program supports adding, listing, searching and deleting medicine records, changing stock quantities, and generating low-stock and expiry reports. Records are loaded from and saved to `data/medicines.csv`. Input validation checks non-empty text fields, whole-number quantities and `YYYY-MM-DD` expiry dates. The program prevents stock from becoming negative.

The expiry report classifies a record as `EXPIRED`, `EXPIRING SOON` (within the 30-day warning window) or `OK`. The low-stock report lists records with fewer than 10 units. The thresholds are simple project defaults rather than pharmacy recommendations.

## 3. Main design and data decisions

The included CSV has six synthetic records and the fields ID, medicine name, active ingredient, quantity, expiry date and category. It was created for this project; no external dataset is used. No real patient or health records are stored.

`main.py` is responsible for the terminal menu. `src/pharmacy.py` contains the `PharmacyStockManager` class and reusable operations. Medicine records are dictionaries stored in a list while the program runs. CSV is used for persistence because it is simple to inspect and appropriate for a Basic-level project. The notebook uses pandas to inspect the same CSV and Matplotlib to visualise stock quantities.

## 4. Testing and known issues

The automated test suite covers adding and saving records, invalid dates, negative quantities, stock updates, preventing negative stock, deletion, low-stock reporting, expiry classification and searching. Run it from the repository root:

```bash
python -m unittest discover -s tests -v
```

The notebook also demonstrates a search, an expiry report and invalid-date handling. Before submission, the student must rerun all notebook cells and the unit tests in the actual submission environment and retain genuine output evidence.

## 5. Plan toward final submission

The final package includes the source code, README, notebook, test suite, final report and this interim-report copy. Remaining user-side actions are to push the files to the stated GitHub repository, upload the reports and notebook to the relevant STIX assignment area, record the individual five-minute presentation, add the shareable video link to the README and STIX, and capture genuine screenshots if requested.

## 6. Individual contribution

This is an Individual topic. The project is associated with Hasan Yunus Zengin (@Hasanyunuszengin). AI assistance was used for planning, code drafting/review and documentation. The student must personally review the code, run it, understand the implementation and be able to explain or modify any part during assessment. The GitHub commit history must reflect the student's actual work and must not be fabricated.
