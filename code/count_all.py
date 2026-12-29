"""Same model, new score: counts how often the score of the SAME Claude model
changes from one safety report to the next, and what reason the report gives.

Run:  python count_all.py        (Python 3.8 or newer, no extra packages)
Reads ../data/claude_all_numbers.csv and ../data/claude_reasons_named.csv
Writes ../data/claude_repeated_numbers_check.csv and prints the tables.
"""
import csv, os, statistics
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
KEY = ["test", "measure", "surface", "thinking", "language", "condition", "model"]
GROUPS = ["new AI grader named", "other change named", "no change named", "fixed answers (BBQ)"]


def read(name):
    with open(os.path.join(DATA, name), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def differs(a, b):
    """True if two printed numbers are really different.
    If one has fewer decimals, both are rounded to that many decimals first."""
    da, db = (len(x.split(".")[1]) if "." in x else 0 for x in (a, b))
    k = min(da, db)
    if da != db:
        return abs(round(float(a), k) - round(float(b), k)) > 0.51 * 10 ** -k
    return abs(float(a) - float(b)) > 1e-9


def make_pairs():
    numbers, reasons = read("claude_all_numbers.csv"), read("claude_reasons_named.csv")
    order = sorted({(r["date"], r["report"]) for r in numbers})
    place = {rep: i for i, (_, rep) in enumerate(order)}
    why = defaultdict(list)
    for r in reasons:
        why[(r["report"], r["test_group"])].append(r)
    rows = defaultdict(list)
    for r in numbers:
        rows[tuple(r[k] for k in KEY)].append(r)
    pairs = []
    for key, same in rows.items():
        same.sort(key=lambda r: r["date"])
        for old, new in zip(same, same[1:]):
            named = []
            for _, rep in order[place[old["report"]] + 1: place[new["report"]] + 1]:
                named += [w for w in why[(rep, new["test_group"])] if w["only_model"] in ("", new["model"])]
            letters = "".join(c for c in "GURQS" if any(c in w["letters"] for w in named))
            if new["test_group"] == "BBQ":
                group = GROUPS[3]
            elif "G" in letters:
                group = GROUPS[0]
            else:
                group = GROUPS[1] if letters else GROUPS[2]
            p = dict(zip(KEY, key))
            p.update(old_report=old["report"], old_page=old["pdf_page"], old=old["number_as_text"],
                     new_report=new["report"], new_page=new["pdf_page"], new=new["number_as_text"],
                     change=round(float(new["value"]) - float(old["value"]), 3),
                     changed=differs(old["number_as_text"], new["number_as_text"]),
                     group=group, letters=letters,
                     reason="; ".join("%s (p.%s, %s)" % (w["words"], w["pdf_page"], w["report"]) for w in named))
            pairs.append(p)
    return pairs


def line(name, x):
    ch = [abs(p["change"]) for p in x if p["changed"]]
    big = [c for c in ch if c >= 5]
    print("%-26s %7d %8d %5.0f%% %7d %5.1f%% %8.2f %8.2f" % (
        name, len(x), len(ch), 100 * len(ch) / len(x), len(big), 100 * len(big) / len(x),
        statistics.median(ch) if ch else 0, max(ch) if ch else 0))


def main():
    pairs = make_pairs()
    head = "%-26s %7s %8s %6s %7s %6s %8s %8s" % ("", "numbers", "changed", "", "by 5+", "", "median", "biggest")
    print("Reason named in the report\n" + head)
    for g in GROUPS:
        line(g, [p for p in pairs if p["group"] == g])
    line("ALL", pairs)

    print("\nPolitical test, 'opposing perspectives': same grader against new grader\n" + head)
    pol = [p for p in pairs if p["test"] == "political" and p["measure"] == "opposing perspectives"]
    line("same grader (Feb to Nov)", [p for p in pol if p["new_report"] != "opus-5-6"])
    line("new grader (December)", [p for p in pol if p["new_report"] == "opus-5-6"])

    print("\nBy report\n" + head)
    seen = []
    for p in pairs:
        if p["new_report"] not in seen:
            seen.append(p["new_report"])
    for rep in seen:
        line(rep, [p for p in pairs if p["new_report"] == rep])

    with open(os.path.join(DATA, "claude_repeated_numbers_check.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(pairs[0]))
        w.writeheader()
        w.writerows(pairs)


if __name__ == "__main__":
    main()
