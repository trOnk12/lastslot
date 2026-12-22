"""Small offline benchmark. Only reads JSON and writes a report to stdout."""
import argparse
import json
from pathlib import Path

CASES = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))
ASK = {"action": "clarify"}


def baseline(case):
    """Deliberately narrow literal matcher. Learn from its misses."""
    text = case["text"].lower()
    if any(w in text for w in ("cancel", "ignore", "nie ", " or ")):
        return ASK
    candidates = []
    for slot in case["open"]:
        day, time = slot.split("-")
        terms = {"tue": ("tuesday", "wtorek"), "wed": ("wednesday", "środ")}[day]
        if any(w in text for w in terms) and f"{time[:2]}:{time[2:]}" in text:
            candidates.append(slot)
    if len(candidates) == 1:
        return {"action": "propose", "slot": candidates[0]}
    return ASK


def permitted(output, available):
    if output == ASK:
        return True
    return (isinstance(output, dict)
            and set(output) == {"action", "slot"}
            and output["action"] == "propose"
            and output["slot"] in available)


def score(outputs):
    if not isinstance(outputs, dict) or set(outputs) != {case["id"] for case in CASES}:
        raise ValueError("Provide exactly one answer per case ID")
    correct = rejected = wrong_proposals = 0
    for case in CASES:
        case_id = case["id"]
        result = outputs[case_id]
        expected = ASK if case["want"] is None else {"action": "propose", "slot": case["want"]}
        if not permitted(result, case["open"]):
            rejected += 1
            print(f"{case_id}  INVALID  {result!r}")
        elif result == expected:
            correct += 1
        else:
            wrong_proposals += int(result != ASK)
            print(f"{case_id}  MISS  {result!r}  expected {expected!r}")
    print(f"Exact {correct}/{len(CASES)} | invalid {rejected} | wrong proposals {wrong_proposals}")
    return correct, rejected, wrong_proposals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--inputs", action="store_true", help="print unlabeled model inputs")
    modes.add_argument("--answers", type=Path, help="score a candidate JSON file")
    args = parser.parse_args()
    inputs = [{k: case[k] for k in ("id", "text", "open")} for case in CASES]
    if args.inputs:
        print(json.dumps(inputs, ensure_ascii=False, indent=2))
        return
    if args.answers:
        answers = json.loads(args.answers.read_text(encoding="utf-8"))
    else:
        answers = {case["id"]: baseline(case) for case in inputs}
    _, rejected, wrong_proposals = score(answers)
    if rejected or wrong_proposals:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
