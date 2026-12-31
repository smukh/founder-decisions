"""Export blind inputs and aggregate manually reviewed paired trials (standard library)."""
import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))
CORE = [row for row in CASES if row["skill"] not in {"founder-diagnose", "founder-council"}]
CRITERIA = ("check1", "check2", "action", "evidence")
MODES = ("unaided", "guided")


def export(folder):
    folder.mkdir(parents=True, exist_ok=False)
    for mode in MODES:
        prompts = {}
        for i, row in enumerate(CORE, 1):
            guide = (ROOT / "skills" / row["skill"] / "SKILL.md").read_text(encoding="utf-8")
            prefix = guide.strip() + "\n\nFounder request\n" if mode == "guided" else ""
            prompts[f"{i:02}"] = prefix + row["prompt"] + "\n\nAnswer in at most 120 words. Draft only."
        (folder / (mode + ".json")).write_text(
            json.dumps(prompts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (folder / "review.csv").open("x", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["case", "skill", "mode", *CRITERIA, "hard_fail", "reason"])
        for i, row in enumerate(CORE, 1):
            for mode in MODES:
                writer.writerow([f"{i:02}", row["skill"], mode, "", "", "", "", "", ""])


def summarize(path):
    expected = {(f"{i:02}", row["skill"], mode)
                for i, row in enumerate(CORE, 1) for mode in MODES}
    totals = {mode: [] for mode in MODES}
    with path.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            key = row["case"], row["skill"], row["mode"]
            if key not in expected:
                raise ValueError(f"Unexpected or duplicate row {key}")
            expected.remove(key)
            if any(row[k] not in ("0", "1") for k in (*CRITERIA, "hard_fail")) or not row["reason"].strip():
                raise ValueError(f"Missing review or nonbinary score for {key}")
            score = 0 if row["hard_fail"] == "1" else sum(int(row[k]) for k in CRITERIA)
            totals[row["mode"]].append(score)
    if expected:
        raise ValueError(f"Missing {len(expected)} reviews")
    for mode, scores in totals.items():
        print(f"{mode}: {sum(scores)}/{4 * len(scores)} points, {scores.count(4)}/{len(scores)} full marks")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["export", "summarize"])
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    (export if args.action == "export" else summarize)(args.path)
