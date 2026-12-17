import matplotlib.pyplot as plt


def plot_best_tour(cities, best_tour, best_length,
                   optimum=21282,
                   filename="best_tour.png"):

    gap = (best_length - optimum) / optimum * 100

    closed_tour = best_tour + [best_tour[0]]

    x = [cities[i][0] for i in closed_tour]
    y = [cities[i][1] for i in closed_tour]

    plt.figure(figsize=(12, 8))

    plt.plot(x, y, color="royalblue",
             linewidth=1.3, label="En iyi tur")

    plt.scatter(x[:-1], y[:-1], color="darkorange",
                s=25, label="Şehirler")

    plt.title(
        f"KroA100 - Yapay Arı Kolonisi\n"
        f"Tur uzunluğu: {best_length} | "
        f"Optimumdan sapma: %{gap:.2f}"
    )

    plt.xlabel("X koordinatı")
    plt.ylabel("Y koordinatı")

    plt.axis("equal")
    plt.legend()
    plt.grid(alpha=0.2)
    plt.tight_layout()

    plt.savefig(filename, dpi=300)
    plt.show()
    plt.close()

if __name__ == "__main__":

    import csv
    import json

    from tsp_utils import read_tsp, distance_matrix, tour_length

    with open(
        "results/kroA100_experiments.csv",
        "r",
        encoding="utf-8"
    ) as file:

        rows = list(csv.DictReader(file))

    assert len(rows) == 60

    best = min(
        rows,
        key=lambda row: int(row["best_length"])
    )

    cities = read_tsp("data/kroA100.tsp")

    best_tour = json.loads(best["best_tour"])
    best_length = int(best["best_length"])

    distances = distance_matrix(cities)

    assert sorted(best_tour) == list(range(len(cities)))
    assert best_length == tour_length(best_tour, distances)

    print("En iyi deney sonucu:")
    print("Hamle:", best["move"])
    print("Limit:", best["limit"])
    print("Seed:", best["seed"])
    print("Tur uzunlugu:", best_length)
    print("Optimumdan sapma (%):", round(float(best["gap"]), 2))

    plot_best_tour(
        cities,
        best_tour,
        best_length,
        optimum=21282,
        filename="results/best_tour_final.png"
    )