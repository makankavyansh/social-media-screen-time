# Mental Health & Social Media Analytics Project

This package contains the complete project files for the Mental Health & Social Media Analytics project.

## Included Files

- `app.py` — Streamlit interactive dashboard.
- `requirements.txt` — Python packages required to run the dashboard.
- `README.md` — Project documentation.
- `EXCEL QUERIES.xlsx` — Excel analysis workbook, including cleaned project data, queries/pivot-style summaries, and dashboard sheet.
- `POWER BI QUERIES.pbix` — Power BI project file.
- `PYTHON QUERIES.ipynb` — Python/Google Colab notebook containing the analysis workflow.

## Dataset

The Excel workbook contains a sheet named `cleaned data of project` with 7,000 participant records and 26 columns, including age, gender, occupation, region, most-used platform, daily screen hours, notifications, sleep, anxiety, wellbeing and related measures.

## Run the Streamlit Dashboard

1. Install Python 3.10+.
2. Open a terminal in this project folder.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the dashboard:

```bash
streamlit run app.py
```

The dashboard automatically loads `EXCEL QUERIES.xlsx` from the same folder (sheet: `cleaned data of project`). If that Excel file is unavailable, it can fall back to `mental_health_dataset.csv` when present.

## Main Dashboard Features

- Participant count and KPI cards
- Average age, screen time and sleep
- Anxiety, life satisfaction, FOMO and loneliness metrics
- Filters for gender, occupation, region and most-used platform
- Screen time by occupation and region
- Anxiety by gender
- Screen-time distribution
- Screen time vs anxiety
- Screen time vs sleep
- Sleep by gender and occupation
- Social-media platform usage
- Screen time by wellbeing band
- Notifications vs anxiety
- Age vs screen time
- Gender distribution
- Digital-detox analysis
- Filtered-data table and CSV download

## Tools Used

Python, Pandas, NumPy, Matplotlib, Seaborn, Streamlit, Microsoft Excel and Microsoft Power BI.

## Notes

`POWER BI QUERIES.pbix` requires Microsoft Power BI Desktop to open/edit. `PYTHON QUERIES.ipynb` can be opened in Jupyter Notebook or Google Colab. The notebook's original workflow references `mental_health_dataset.csv`; keep that CSV available if you want to reproduce the notebook exactly.
