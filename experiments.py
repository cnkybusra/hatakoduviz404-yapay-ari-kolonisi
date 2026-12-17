import csv
import json
import time
from pathlib import Path

from tsp_utils import read_tsp, distance_matrix
from abc_algorithm import artificial_bee_colony


def run_experiments(dataset, optimum, limits,
                    moves, seeds, iterations):

    cities = read_tsp(f"data/{dataset}.tsp")
    distances = distance_matrix(cities)

    results = []

    for move in moves:
        for limit in limits:
            for seed in seeds:

                start = time.perf_counter()

                best_tour, best_length, history = (
                    artificial_bee_colony(
                        distances,
                        food_sources=20,
                        iterations=iterations,
                        limit=limit,
                        move_type=move,
                        seed=seed
                    )
                )

                elapsed = time.perf_counter() - start

                gap = (best_length - optimum) / optimum * 100

                result = {
                    "dataset": dataset,
                    "move": move,
                    "limit": limit,
                    "seed": seed,
                    "food_sources": 20,
                    "iterations": iterations,
                    "best_length": best_length,
                    "gap": gap,
                    "time": elapsed,
                    "best_tour": json.dumps(best_tour),
                    "history": json.dumps(history)
                }

                results.append(result)

                print(
                    f"Hamle: {move} | Limit: {limit} | "
                    f"Seed: {seed} | Uzunluk: {best_length} | "
                    f"Sapma: %{gap:.2f}"
                )

    return results


def save_results(results, filename):

    Path("results").mkdir(exist_ok=True)

    with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":

    results = run_experiments(
        dataset="kroA100",
        optimum=21282,
        limits=[500, 1000, 2000],
        moves=["swap", "2-opt"],
        seeds=list(range(1, 11)),
        iterations=10000
    )

    save_results(
        results,
        "results/kroA100_experiments.csv"
    )

    print("Toplam deney sayisi:", len(results))
    print("Deneyler tamamlandi!")