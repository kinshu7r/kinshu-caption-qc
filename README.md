# Check SRT subtitles with Caption QC

Flag overlapping cues, long subtitle lines, and high reading speeds before delivering a Reel, Short, or client video.

## Run the included example

From the repository root, use Python 3.10 or newer:

```sh
python3 scripts/run.py example.json
python3 check.py
```

The [example](example.json) reports cue 2 at **30 characters per second**, with an overlap, a long line, and a reading-speed flag. Compare the full JSON output with [expected.json](expected.json).

## Check your own subtitle export

Export your captions as a UTF-8 `.srt` file and save it as `captions.srt` in the repository directory. Convert it to the tool's JSON input and run the check:

```sh
python3 - <<'PY' > captions-input.json
import json
from pathlib import Path

srt = Path("captions.srt").read_text(encoding="utf-8-sig")
print(json.dumps({"srt": srt, "max_line": 42, "max_cps": 18}, ensure_ascii=True))
PY

python3 scripts/run.py captions-input.json
```

Use `max_line` for the maximum characters on one line and `max_cps` for the maximum characters per second. The defaults are 42 and 18. Adjust them to match your client's delivery requirements.

| Flag | What to review |
| --- | --- |
| `overlap` | The cue starts before the latest end time of earlier cues in file order. Check cue order and timing. |
| `long_line` | A line exceeds `max_line`. Wrap it at a natural break or shorten it. |
| `fast_reading` | The cue exceeds `max_cps`. Consider a longer display time or tighter wording. |

Counts include spaces and any inline markup in the subtitle text. Review the final line breaks and placement in the video preview before export. Invalid input exits with code 2.

## Example result

Run `python3 scripts/run.py example.json` from the repository root. The included sample produces this output.

```json
{
  "cues": [
    {
      "cue": 1,
      "cps": 7.0,
      "issues": []
    },
    {
      "cue": 2,
      "cps": 30.0,
      "issues": [
        "overlap",
        "long_line",
        "fast_reading"
      ]
    }
  ]
}
```

[Report a problem or propose a change](CONTRIBUTING.md)
