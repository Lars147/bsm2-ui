# BSM2 UI (Render-ready)

No-code Weboberfläche für `bsm2-python`.

## Lokal starten

```bash
cd bsm2-ui
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy auf Render

1. Repo nach GitHub pushen (Ordner `bsm2-ui` enthalten).
2. In Render: **New +** → **Blueprint**.
3. GitHub-Repo auswählen (Render erkennt `render.yaml`).
4. Deploy starten.

Render nutzt:
- Build: `pip install -r requirements.txt`
- Start: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`

## V1 Umfang
- BSM2OL Simulation (frei wählbare Dauer)
- KPI Cards (IQI, EQI, Sludge, Aeration, OCI)
- Zeitreihenplot (SNH, SNO, SO, TSS, Q, TEMP)
- CSV Export
