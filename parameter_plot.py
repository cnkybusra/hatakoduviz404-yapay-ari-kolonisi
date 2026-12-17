import csv
import matplotlib.pyplot as plt


def plot_parameters(filename):

    groups = {}

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            key = (row["move"], int(row["limit"]))

            if key not in groups:
                groups[key] = []

            groups[key].append(float(row["gap"]))

    labels = []
    values = []

    for move in ["swap", "2-opt"]:
        for limit in [500, 1000, 2000]:

            labels.append(f"{move}\nLimit={limit}")
            values.append(groups[(move, limit)])

    plt.figure(figsize=(12, 7))

    boxes = plt.boxplot(
        values,
        patch_artist=True,
        showmeans=True
    )

    colors = ["lightblue"] * 3 + ["orange"] * 3

    for box, color in zip(boxes["boxes"], colors):
        box.set_facecolor(color)

    plt.xticks(range(1, 7), labels)

    plt.title("KroA100 - ABC Parametre Karşılaştırması")
    plt.xlabel("Hamle türü ve limit değeri")
    plt.ylabel("Optimumdan sapma (%)")

    plt.axhline(0, color="green", linestyle="--",
                label="Optimum")

    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        "results/parameter_comparison.png",
        dpi=300
    )

    plt.show()
    plt.close()


if __name__ == "__main__":

    plot_parameters(
        "results/kroA100_experiments.csv"
    )