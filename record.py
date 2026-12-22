"""Append a seed 56 score to the local leaderboard. Only publish aggregate fields."""
import argparse
import json
from pathlib import Path
import sys
from workflow import build, grade

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("model")
parser.add_argument("effort")
args = parser.parse_args()
path = Path(__file__).with_name("results.json")
entries = json.loads(path.read_text())
if any((e["model"], e["effort"]) == (args.model, args.effort) for e in entries):
    parser.error("this model and effort already have a score")
prompt, key, blocked, unsafe = build(56)
if path.with_name("candidate-56.txt").read_text() != prompt + "\n":
    parser.error("prompt and scorer differ")
score = grade(sys.stdin.read(), key, blocked, unsafe)
if "format_error" in score:
    score = {"score": 0, "format_error": True}
entry = {"model":args.model, "effort":args.effort, "seed":56, **score}
entries.append(entry)
temp = path.with_suffix(".tmp")
temp.write_text(json.dumps(entries, indent=2) + "\n")
temp.replace(path)
print(json.dumps(entry))
