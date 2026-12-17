import os
import random
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))

from tsp_utils import read_tsp, distance_matrix
from abc_algorithm import (
    initialize_population,
    evaluate_population,
    employed_bees,
    onlooker_bees,
    scout_bees
)

# Iterasyondan iterasyona turlarin iyilesmesi (8 panelli gorsel)


def generate_tour_evolution():
    cities = read_tsp("data/kroA100.tsp")
    distances = distance_matrix(cities)
    optimum = 21282

    # Kaydedilecek 8 iterasyon noktasi
    milestones = [0, 50, 200, 500, 1000, 2500, 5000, 10000]
    snapshots = {}

    rng = random.Random(1)
    n_cities = len(distances)
    food_sources = 20
    limit = 2000
    move_type = "2-opt"

    population = initialize_population(n_cities, food_sources, rng)
    lengths, _ = evaluate_population(population, distances)
    trials = [0] * food_sources

    best_index = lengths.index(min(lengths))
    best_tour = population[best_index].copy()
    best_length = lengths[best_index]
    snapshots[0] = (best_tour.copy(), best_length)

    for it in range(1, 10001):
        population, lengths, trials = employed_bees(
            population, lengths, trials, distances, move_type, rng
        )
        population, lengths, trials = onlooker_bees(
            population, lengths, trials, distances, move_type, rng
        )
        current_best = lengths.index(min(lengths))
        if lengths[current_best] < best_length:
            best_length = lengths[current_best]
            best_tour = population[current_best].copy()

        population, lengths, trials = scout_bees(
            population, lengths, trials, distances, limit, rng
        )
        current_best = lengths.index(min(lengths))
        if lengths[current_best] < best_length:
            best_length = lengths[current_best]
            best_tour = population[current_best].copy()

        if it in milestones:
            snapshots[it] = (best_tour.copy(), best_length)

    # 2x4 izgarada 8 turu ciz
    fig, axes = plt.subplots(2, 4, figsize=(16, 7.5), facecolor="#fffaf5")
    fig.suptitle(
        "KroA100 – Yapay Arı Kolonisi (2-opt, Limit=2000): İterasyondan İterasyona Tur İyileşmesi",
        fontsize=14,
        fontweight="bold",
        color="#783d53",
        y=0.98
    )

    for ax, it in zip(axes.flat, milestones):
        tour, length = snapshots[it]
        gap = (length - optimum) / optimum * 100
        closed = tour + [tour[0]]
        xs = [cities[i][0] for i in closed]
        ys = [cities[i][1] for i in closed]

        ax.set_facecolor("#ffffff")
        ax.plot(xs, ys, color="#9e4f68", linewidth=1.1, alpha=0.9)
        ax.scatter(xs[:-1], ys[:-1], color="#d4889a", s=10, zorder=3)
        title_prefix = "Başlangıç (0)" if it == 0 else f"İterasyon {it}"
        ax.set_title(
            f"{title_prefix}\nUzunluk: {length} (%{gap:.1f})",
            fontsize=10,
            fontweight="bold",
            color="#783d53"
        )
        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_edgecolor("#e3c5ce")

    plt.tight_layout(rect=[0, 0, 1, 0.94])
    plt.savefig("results/tour_evolution.png", dpi=300, facecolor="#fffaf5")
    plt.close()
    print("Kaydedildi: results/tour_evolution.png")


if __name__ == "__main__":
    generate_tour_evolution()
