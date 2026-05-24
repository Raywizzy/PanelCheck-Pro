# PanelCheck Pro

PanelCheck Pro is a practical electrical panel schedule and load-checking tool
for small commercial and residential distribution boards.

It checks:

- connected load
- demand load
- main breaker spare capacity
- overloaded circuits
- phase imbalance
- panel warnings and recommendations

## Screenshots

Dashboard:

![PanelCheck dashboard](assets/screenshots/dashboard.png)

Phase loading chart:

![Phase loading chart](assets/screenshots/phase-chart.png)

## Run

```bash
python3 -m http.server 5178
```

Open:

```text
http://127.0.0.1:5178
```

## Test

```bash
python3 -m unittest discover -s tests -v
```

## Export Report

```bash
PYTHONPATH=. python3 tools/export_sample_report.py
```

## Safety Note

This is a planning and portfolio tool. Real electrical design must be checked by
a qualified electrician or electrical engineer against local regulations,
protective devices, cable sizes, fault levels, installation method, and earthing.

## Author

Raymond Mokolo
