"""Flag overlapping cues, lines that are too long, and fast-reading subtitles."""
import argparse
import json
from pathlib import Path

import math
import re

TIME = r"(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})"
CUE = re.compile(TIME + r"\s+-->\s+" + TIME)


def millis(parts):
    hours, minutes, seconds, ms = map(int, parts)
    return ((hours * 60 + minutes) * 60 + seconds) * 1000 + ms


def run(data):
    srt = data["srt"].strip("\ufeff\n\r ")
    max_line = data.get("max_line", 42)
    max_cps = data.get("max_cps", 18)
    if type(max_line) is not int or max_line < 1 or not math.isfinite(max_cps) or max_cps <= 0:
        raise ValueError("provide positive caption thresholds")
    if not srt:
        raise ValueError("subtitle text must not be empty")
    rows = []
    last_end = -1
    for block in re.split(r"\n\s*\n", srt.replace("\r\n", "\n")):
        lines = block.splitlines()
        match = CUE.fullmatch(lines[1].strip()) if len(lines) > 2 else None
        if not match or not lines[0].strip().isdecimal():
            raise ValueError("each cue needs a numeric ID, a supported SubRip time range and text")
        start = millis(match.groups()[:4])
        end = millis(match.groups()[4:])
        if end <= start:
            raise ValueError("cue end must follow its start")
        cps = sum(len(line) for line in lines[2:]) * 1000 / (end - start)
        issues = []
        if start < last_end:
            issues.append("overlap")
        if max(map(len, lines[2:])) > max_line:
            issues.append("long_line")
        if cps > max_cps:
            issues.append("fast_reading")
        last_end = max(last_end, end)
        rows.append({"cue": int(lines[0]), "cps": round(cps, 2), "issues": issues})
    return {"cues": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON input")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("input must be a JSON object")
        result = run(payload)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
        parser.exit(2, f"Invalid input: {error}\n")


if __name__ == "__main__":
    main()
