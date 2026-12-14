# Individual presentation — approximately 5 minutes

**Project:** Pharmacy Stock and Expiry Tracker (SE307-33)  
**Presenter:** Hasan Yunus Zengin (240201038)  
**Repository:** https://github.com/HasanYunusZengin/pharmacy-stock-and-expiry-date

> This is a speaking guide, not a video recording. Record your own screen and voice, then add an instructor-accessible share link to `video.md` and `README.md`.

## 0:00–0:35 — Introduction

“Hello, my name is Hasan Yunus Zengin. My SE307 individual project is the Pharmacy Stock and Expiry Tracker. It is a basic Python terminal application that uses synthetic medicine records. Its purpose is to make a small example inventory easier to manage and to identify low-stock and expiry-date issues.”

## 0:35–1:15 — Data and design

“The data is stored in a CSV file. Each record has an ID, medicine name, active ingredient, quantity, expiry date and category. I used dictionaries for medicine records and a list to manage them in memory. The PharmacyStockManager class contains the main operations, while main.py provides the terminal menu.”

## 1:15–3:25 — Live demonstration

1. In a terminal at the project root, run `python main.py`.
2. Choose **2** to list the existing sample records.
3. Choose **7** and search for `para` to show searching by active ingredient.
4. Choose **1** and add a clearly synthetic example record. Use a future date in YYYY-MM-DD format.
5. Choose **3** and update that record's stock quantity.
6. Choose **6** to show the low-stock report.
7. Choose **5** to show expiry statuses.
8. Optionally try an invalid expiry date when adding a record to show validation.
9. Choose **0** to save and exit. Reopen the program and list records to show persistence.

## 3:25–4:15 — Testing

“The project includes automated unit tests for adding and saving records, invalid dates and quantities, stock updates, preventing negative stock, deletion, low-stock reporting, expiry classification and searching. I run them with `python -m unittest discover -s tests -v`.” Run this command and show the real output.

## 4:15–5:00 — Limitations and conclusion

“This is an educational prototype using synthetic data. It is not connected to a real pharmacy and does not manage batches, suppliers, users or barcodes. Possible future improvements include batch-level expiry tracking and configurable alerts. Thank you.”

## Recording checklist

- [ ] Show your face and speak clearly if required by the instructor; every member requirement is satisfied by the individual presenter.
- [ ] Show the running application and real test output.
- [ ] Keep the recording around five minutes.
- [ ] Upload as an unlisted video or a shareable Drive file with instructor access.
- [ ] Paste the link in `video.md`, `README.md` and the STIX final submission.
