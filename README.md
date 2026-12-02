# SOC Sentinel

**A lightweight Security Operations Center (SOC) dashboard for SSH authentication-log triage.**

SOC Sentinel analyses Linux SSH authentication logs, groups activity by source IP, and highlights repeated failed logins or a successful login from an IP that also produced failures. It is designed as a small, explainable blue-team portfolio project.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Flask](https://img.shields.io/badge/Flask-3.x-black)
![Tests](https://github.com/anshita27789/SOC-Sentinel/actions/workflows/tests.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-green)

## What it does

- Accepts a pasted SSH log or a local `.log` / `.txt` upload (1 MB limit).
- Detects failed authentication and accepted-login events.
- Aggregates events by source IP and displays counts.
- Flags repeated failures using a configurable threshold.
- Highlights IPs with both failed and successful authentication events.
- Processes submitted log text in memory; it does not save uploaded logs.

## Quick start

**Requirements:** Python 3.11 or newer.

```bash
git clone https://github.com/anshita27789/SOC-Sentinel.git
cd SOC-Sentinel

python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Example workflow

1. Start the app and load the included sample log.
2. Set the failed-attempt threshold.
3. Select **Analyse logs**.
4. Review the source-IP summary and alerts.
5. Validate suspicious activity against your environment before taking action.

The sample uses documentation-only IP ranges and is not evidence of real attacks.

## Detection logic

| Signal | Behaviour |
| --- | --- |
| Failed authentication | Counts matching SSH failure events |
| Successful authentication | Counts accepted password/public-key events |
| Repeated failures | Alerts when failures meet the selected threshold |
| Mixed activity | Alerts when an IP has both failures and a successful login |

This is a transparent rule-based demonstration, not a production SIEM or an automated incident-response system. A triggered rule is an investigation lead, not proof of compromise.

## Tests

Run the unit tests with:

```bash
python -m unittest -v
```

GitHub Actions runs the test suite on pushes and pull requests.

## Project structure

```text
SOC-Sentinel/
├── .github/workflows/tests.yml
├── app.py
├── requirements.txt
├── sample_auth.log
├── test_app.py
├── SECURITY.md
└── README.md
```

## Security and privacy

- Uploaded content is handled in memory and is not persisted by the application.
- The upload limit is 1 MB.
- The development server binds to localhost by default.
- Use sanitised logs when demonstrating the project; authentication logs may contain sensitive operational information.

See [SECURITY.md](SECURITY.md) for responsible-use guidance.

## Roadmap

- Add structured JSON export for analyst hand-off.
- Add event-time filtering and a timeline view.
- Expand parser coverage with fixtures from multiple Linux distributions.
- Add richer tests for malformed and incomplete log lines.

## Author

**Anshita Nautiyal** · [GitHub](https://github.com/anshita27789)
