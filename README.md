# Student support reporting

This Python command-line tool turns a CSV of student support tickets into four reports. The included ten records are fictional and contain no real student information.

## Run on macOS

Open Terminal in the extracted project folder and run

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 dashboard.py
```

## Check the results

Compare your run with [the sample output](example-output.txt).

- IT accounts for 125 response minutes, Enrolment for 105 and Library for 40.
- Three campuses appear in the sample.
- S01, S02 and S03 submitted four, three and two tickets respectively.
- Three of four high-priority requests were closed or resolved, giving a 75% closure rate.

## How it works

SupportTicket stores one row and normalises priority and status. SupportDashboard groups records using dictionaries, identifies distinct campuses using a set and prints the reports. If no high-priority tickets exist, the tool reports that the rate is unavailable.

Keep the headers in support_requests.csv unchanged. Use whole minutes and check missing or invalid entries first. The script treats non-numeric strings as zero, which can understate totals. Keep real student data out of public repositories.
