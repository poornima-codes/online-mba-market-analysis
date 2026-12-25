# Online MBA Market & Competitor Analysis

Interactive dashboard for comparing online MBA program offerings.

## Features
- Filter programs by specialisation, learning mode and fee.
- Compare fees, duration and eligibility.
- Visualise fee positioning and fee versus duration.
- Export filtered comparison data to CSV.

## Run
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Data quality
The included `universities.csv` contains illustrative sample records, not verified current university data. Replace it with information checked against official university sources before using it for real decisions.
