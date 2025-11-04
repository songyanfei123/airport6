# 공항 데이터 조회 시스템 (Airport Data Dashboard)

A Streamlit dashboard for searching global airports using the **AeroDataBox** API.

## Features
- No password (open access)
- Automatically uses AERODATABOX_KEY from secrets or sidebar input
- City or airport code search
- Display airport name, city, country, IATA, ICAO
- Blue-white gradient background

## Secrets
Optionally, you can add this to `.streamlit/secrets.toml`:
```toml
AERODATABOX_KEY = "your_rapidapi_key"
```

Or simply enter your key directly in the sidebar.

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Cloud
1. Push to GitHub.
2. In Streamlit Cloud, set Main file = `app.py`.
3. Add in "Advanced Settings → Secrets" (optional):
   ```
   AERODATABOX_KEY = "your_rapidapi_key"
   ```