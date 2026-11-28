"""Кейс 2 (ЭЛМА). Восстановление процесса по журналу событий.

Вход:  data/elma_case2_students.csv
Выход: data/variants.csv, data/student_transitions.csv, data/transitions_frequency.csv
"""
import collections
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, "data", "elma_case2_students.csv")


def main():
    with open(SOURCE, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    processes = collections.defaultdict(list)
    for r in rows:
        processes[r["ProcessInstanceId"]].append(r)
    for events in processes.values():
        events.sort(key=lambda e: int(e["EventIndex"]))

    routes = collections.Counter()
    transitions = collections.Counter()
    for events in processes.values():
        names = [e["ActivityName"] for e in events]
        routes[" > ".join(names)] += 1
        for source, target in zip(names, names[1:]):
            transitions[(source, target)] += 1

    total = len(processes)
    variants = []
    for index, (route, count) in enumerate(routes.most_common(), start=1):
        variants.append([f"V{index}", route, count, round(count / total, 3)])

    with open(os.path.join(ROOT, "data", "variants.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Variant", "Route", "NumberOfCases", "Share"])
        writer.writerows(variants)

    with open(os.path.join(ROOT, "data", "student_transitions.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["SourceActivity", "TargetActivity"])
        for (source, target), _ in sorted(transitions.items()):
            writer.writerow([source, target])

    with open(os.path.join(ROOT, "data", "transitions_frequency.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["SourceActivity", "TargetActivity", "Count"])
        for (source, target), count in transitions.most_common():
            writer.writerow([source, target, count])

    print("processes", total, "variants", len(variants), "transitions", len(transitions))
    for row in variants:
        print(row[0], row[2], row[3], row[1][:90])


if __name__ == "__main__":
    main()
