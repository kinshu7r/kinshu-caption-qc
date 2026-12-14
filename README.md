# Caption QC

Flag overlapping cues, lines that are too long, and fast-reading subtitles.

## Run locally

Requires Python 3.10 or newer. No external packages or accounts are required.

```sh
python3 scripts/run.py example.json
python3 check.py
```

The command prints JSON to standard output. Use `example.json` as an input template and compare
its results with `expected.json`. Invalid input exits with code 2.

## Input and interpretation

Paste SubRip text into the srt string. Use optional positive max_line and max_cps values (defaults 42 and 18). Character counts include spaces inside each line. HTML tags count as text. Overlap is measured against the latest end of earlier cues in file order.
