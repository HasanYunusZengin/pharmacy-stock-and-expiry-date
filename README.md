# Pharmacy Stock and Expiry Tracker

**Course:** SE307 Programming with Python · Fall 2026–27  
**Topic code:** SE307-33  
**Working mode:** Individual  
**Level:** Basic  
**Student:** Hasan Yunus Zengin  
**Student number:** 240201038  
**GitHub username:** @Hasanyunuszengin  
**Repository:** https://github.com/HasanYunusZengin/pharmacy-stock-and-expiry-date

## Members

| Name | Student no. | GitHub username |
|---|---:|---|
| Hasan Yunus Zengin | 240201038 | [@Hasanyunuszengin](https://github.com/HasanYunusZengin) |

## What the project does

The Pharmacy Stock and Expiry Tracker is a Python terminal application for maintaining a small example medicine inventory. It lets a user add, list, search and delete medicine records, update quantities, identify low-stock items, and review expired or soon-to-expire products. Inventory records are saved in a CSV file so that changes remain available after the program closes. All included records are synthetic examples; the program is an educational prototype and is not intended for real dispensing or clinical decisions.

## How to install and run

### Requirements
- Python 3.9 or newer.
- No third-party package is needed for the terminal application.
- The notebook uses pandas, NumPy and Matplotlib.

### Run on your computer

```bash
git clone https://github.com/HasanYunusZengin/pharmacy-stock-and-expiry-date
cd pharmacy-stock-and-expiry-date
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS / Linux: source .venv/bin/activate
python main.py
```

To run the notebook, install its dependencies and launch Jupyter:

```bash
pip install -r requirements.txt
jupyter notebook notebooks/project.ipynb
```

In Jupyter, choose **Kernel → Restart Kernel and Run All**. The notebook loads the CSV and demonstrates the project. If running the terminal application only, the `pip install` step is unnecessary.

## Tests

Run the automated test suite from the repository root:

```bash
python -m unittest discover -s tests -v
```

The packaged test run passed all nine tests. Rerun the tests in your own submission environment before submitting.

## Example output

The terminal menu provides options to add, list, update and delete records, search by medicine name or active ingredient, and display low-stock and expiry reports. The notebook includes a data summary and a stock-by-medicine chart. Screenshots from a student's own live demonstration can be added to `images/` if requested; no fabricated screenshots are included.

## Data

| Data / file | Source | Licence / terms |
|---|---|---|
| `data/medicines.csv` | Created specifically for this project; synthetic sample records | Original synthetic demonstration data; no external dataset licence applies |

No real people's personal data, passwords or health records are stored. Medicine names are used only as illustrative labels. This dataset must not be used for pharmacy operations, treatment, purchasing or dispensing.

## Folder structure

```text
├── README.md
├── requirements.txt
├── main.py
├── src/
│   ├── __init__.py
│   └── pharmacy.py
├── data/
│   └── medicines.csv
├── tests/
│   └── test_pharmacy.py
├── notebooks/
│   └── project.ipynb
├── reports/
│   ├── interim_report.pdf
│   ├── interim_report.md
│   ├── final_report.pdf
│   └── final_report.md
├── video.md
├── PRESENTATION_SCRIPT.md
└── SUBMISSION_CHECKLIST.md
```

## Who did what

| Member | Main responsibilities | Main files / parts |
|---|---|---|
| @Hasanyunuszengin — Hasan Yunus Zengin | Individual project owner; review, execution, verification and presentation responsibility | All project files; see the AI disclosure below |

The GitHub commit history must reflect the student's actual work. Do not create a misleading single end-of-project commit to imply a development history that did not happen. The project files in this archive have been prepared with AI assistance; the student must review and understand the code and make their own commits from their own GitHub account as required by the course.

## External code, libraries and AI tools

| What | Used for | Where |
|---|---|---|
| Python standard library (`csv`, `datetime`, `pathlib`, `unittest`) | CSV persistence, date calculations, file paths and tests | `src/pharmacy.py`, `tests/test_pharmacy.py` |
| pandas | Loading and summarising the sample CSV in the notebook | `notebooks/project.ipynb` |
| NumPy | Reproducible numeric setup / notebook analysis | `notebooks/project.ipynb` |
| Matplotlib | Visualising sample stock quantities | `notebooks/project.ipynb` |
| OpenAI ChatGPT | Assistance with project planning, code drafting/review and documentation | Project source and documentation; student must verify and explain all submitted work |

No external source-code project or third-party code snippet was copied. Dependencies and AI assistance are disclosed above.

## Reports and video

- Interim report: [`reports/interim_report.pdf`](reports/interim_report.pdf)
- Final report: [`reports/final_report.pdf`](reports/final_report.pdf)
- Presentation video: **TO BE ADDED after recording** — see [`video.md`](video.md) and [`PRESENTATION_SCRIPT.md`](PRESENTATION_SCRIPT.md).

The interim report in this package is a retrospective copy; it is not evidence of an on-time Week 10 upload. The presentation link must be added here and submitted in STIX. The instructor must be able to open it.
