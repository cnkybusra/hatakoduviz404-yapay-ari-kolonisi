import csv
import statistics
from collections import defaultdict


def analyze_results(filename):

    groups = defaultdict(list)

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            key = (row["move"], int(row["limit"]))
            groups[key].append(row)

    summary = []

    for (move, limit), rows in groups.items():

        lengths = [int(r["best_length"]) for r in rows]
        gaps = [float(r["gap"]) for r in rows]
        times = [float(r["time"]) for r in rows]

        result = {
            "move": move,
            "limit": limit,
            "runs": len(rows),
            "best": min(lengths),
            "worst": max(lengths),
            "mean": statistics.mean(lengths),
            "std": statistics.stdev(lengths),
            "mean_gap": statistics.mean(gaps),
            "mean_time": statistics.mean(times)
        }

        summary.append(result)

    summary.sort(key=lambda r: r["mean"])

    return summary


def save_summary(summary, filename):

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=summary[0].keys()
        )

        writer.writeheader()
        writer.writerows(summary)


if __name__ == "__main__":

    summary = analyze_results(
        "results/kroA100_experiments.csv"
    )

    for row in summary:

        print("Hamle:", row["move"])
        print("Limit:", row["limit"])
        print("Deney sayisi:", row["runs"])
        print("En iyi:", row["best"])
        print("En kotu:", row["worst"])
        print("Ortalama:", round(row["mean"], 2))
        print("Standart sapma:", round(row["std"], 2))
        print("Ortalama sapma (%):",
              round(row["mean_gap"], 2))
        print("Ortalama sure:",
              round(row["mean_time"], 4))
        print("---------------------------")

    save_summary(
        summary,
        "results/kroA100_summary.csv"
    )

    print("En basarili ayar:")
    print(summary[0]["move"])
    print("Limit:", summary[0]["limit"])
    print("Analiz tamamlandi!")