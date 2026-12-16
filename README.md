# Frame Cadence Audit

Locate timing gaps and repeated or irregular presentation timestamps before diagnosing a choppy export.

## Run

Use Python 3.10 or later. Projects that use named time zones require the system IANA time-zone database or the optional Python tzdata package. From this project directory, run:

```sh
python3 scripts/run.py example.json
python3 check.py
```

Copy `example.json` and replace its values with your own. The tool prints JSON to standard output. Malformed input exits with status 2 and a message on standard error. All provided examples are synthetic.

## Input and output

Provide `fps` as an integer or a rational string such as "30000/1001", `tolerance_ms` and `timestamps_seconds` in presentation order. At least two timestamps are required. The check compares each interval to one expected frame period and labels short, long and non-increasing intervals. Use a source timebase with enough precision. Frame identifiers are zero-based.

Original implementation for Kinshu.ai. Runtime uses the Python standard library. The data and files stay local when the command is run locally.
