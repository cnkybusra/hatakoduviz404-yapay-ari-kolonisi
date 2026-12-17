import csv
import json
import os
import statistics
import time
from pathlib import Path

os.chdir(os.path.dirname(os.path.abspath(__file__)))

from tsp_utils import read_tsp, distance_matrix, tour_length
from comparison_algorithms import (
    nearest_neighbor,
    nearest_neighbor_two_opt,
    genetic_algorithm
)

# KroA100 uzerinde karsilastirma deneyleri (Büşra Cankaya)
# Yontemler: En Yakin Komsu, En Yakin Komsu + 2-opt, Genetik Algoritma


def run_comparison_experiments():
    optimum = 21282
    cities = read_tsp("data/kroA100.tsp")
    distances = distance_matrix(cities)

    # En yakin komsu icin 10 farkli baslangic sehri
    start_cities = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90]

    # Genetik algoritma icin 10 farkli tohum (seed)
    seeds = list(range(1, 11))

    results = []

    # 1. En Yakin Komsu deneyleri
    print("--- En Yakin Komsu (10 farkli baslangic sehri) ---")
    for start_city in start_cities:
        start_time = time.perf_counter()
        tour = nearest_neighbor(distances, start=start_city)
        elapsed = time.perf_counter() - start_time

        length = tour_length(tour, distances)
        gap = (length - optimum) / optimum * 100

        results.append({
            "method": "En Yakin Komsu",
            "run": start_city,
            "best_length": length,
            "gap": gap,
            "time": elapsed,
            "best_tour": json.dumps(tour)
        })
        print(f"Baslangic: {start_city:2d} | Uzunluk: {length} | Sapma: %{gap:.2f} | Sure: {elapsed:.4f}s")

    # 2. En Yakin Komsu + 2-opt deneyleri
    print("\n--- En Yakin Komsu + 2-opt (10 farkli baslangic sehri) ---")
    for start_city in start_cities:
        start_time = time.perf_counter()
        tour = nearest_neighbor_two_opt(distances, start=start_city)
        elapsed = time.perf_counter() - start_time

        length = tour_length(tour, distances)
        gap = (length - optimum) / optimum * 100

        results.append({
            "method": "En Yakin Komsu + 2-opt",
            "run": start_city,
            "best_length": length,
            "gap": gap,
            "time": elapsed,
            "best_tour": json.dumps(tour)
        })
        print(f"Baslangic: {start_city:2d} | Uzunluk: {length} | Sapma: %{gap:.2f} | Sure: {elapsed:.4f}s")

    # 3. Genetik Algoritma deneyleri (ABC ile benzer sure olmasi icin 2000 nesil)
    print("\n--- Genetik Algoritma (10 farkli tohum, 2000 nesil) ---")
    for seed in seeds:
        start_time = time.perf_counter()
        tour, length, _ = genetic_algorithm(
            distances,
            pop_size=100,
            generations=2000,
            pc=0.9,
            pm=0.5,
            k=5,
            elite=2,
            seed=seed
        )
        elapsed = time.perf_counter() - start_time

        gap = (length - optimum) / optimum * 100

        results.append({
            "method": "Genetik Algoritma",
            "run": seed,
            "best_length": length,
            "gap": gap,
            "time": elapsed,
            "best_tour": json.dumps(tour)
        })
        print(f"Seed: {seed:2d} | Uzunluk: {length} | Sapma: %{gap:.2f} | Sure: {elapsed:.2f}s")

    return results


def save_csv(rows, filename):
    Path("results").mkdir(exist_ok=True)
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def build_summary_table(comparison_results, abc_csv_path):
    # Yontemleri sirasiyla grupla
    method_order = [
        "En Yakin Komsu",
        "En Yakin Komsu + 2-opt",
        "Genetik Algoritma",
        "Yapay Ari Kolonisi (ABC)"
    ]

    groups = {}
    for m in method_order:
        groups[m] = []

    # Kendi karsilastirma sonuclarimizi ekle
    for row in comparison_results:
        groups[row["method"]].append({
            "best_length": int(row["best_length"]),
            "gap": float(row["gap"]),
            "time": float(row["time"])
        })

    # ABC'nin en iyi ayarini (2-opt, limit=2000) dosyadan oku
    with open(abc_csv_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["move"] == "2-opt" and int(row["limit"]) == 2000:
                groups["Yapay Ari Kolonisi (ABC)"].append({
                    "best_length": int(row["best_length"]),
                    "gap": float(row["gap"]),
                    "time": float(row["time"])
                })

    summary = []
    for method in method_order:
        rows = groups[method]
        lengths = [r["best_length"] for r in rows]
        gaps = [r["gap"] for r in rows]
        times = [r["time"] for r in rows]

        summary.append({
            "method": method,
            "runs": len(rows),
            "best": min(lengths),
            "worst": max(lengths),
            "mean": round(statistics.mean(lengths), 2),
            "std": round(statistics.stdev(lengths), 2),
            "mean_gap": round(statistics.mean(gaps), 2),
            "mean_time": round(statistics.mean(times), 4)
        })

    return summary


if __name__ == "__main__":
    results = run_comparison_experiments()
    save_csv(results, "results/comparison_experiments.csv")

    summary = build_summary_table(results, "results/kroA100_experiments.csv")
    save_csv(summary, "results/method_comparison_summary.csv")

    print("\n================ OZET KARSILASTIRMA TABLOSU (KroA100, Optimum=21282) ================")
    for row in summary:
        print(
            f"{row['method']:26s} | En iyi: {row['best']} | "
            f"Ort: {row['mean']:8.2f} | Std: {row['std']:7.2f} | "
            f"Sapma: %{row['mean_gap']:5.2f} | Sure: {row['mean_time']:.4f}s"
        )
    print("Deneyler ve ozet tablo kaydedildi!")
