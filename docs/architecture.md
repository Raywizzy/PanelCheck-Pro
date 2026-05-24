# Architecture

PanelCheck Pro is a static browser dashboard with a Python reference calculation
engine.

- `index.html`, `styles.css`, and `app.js` implement the dashboard.
- `src/panelcheck_calculations.py` calculates circuit current, demand load,
  phase loading, panel load, spare capacity, and warnings.
- `src/panelcheck_reports.py` exports sample CSV reports.
- GitHub Actions runs the unit tests.
