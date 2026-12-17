import csv
import os
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Grafik 4: Yontem Karsilastirma Grafigi (Büşra Cankaya)
# En Yakin Komsu, NN + 2-opt, Genetik Algoritma ve ABC (2-opt, limit=2000)


def plot_method_comparison(comparison_csv, abc_csv):
    groups = {
        "En Yakin Komsu": [],
        "En Yakin Komsu + 2-opt": [],
        "Genetik Algoritma": [],
        "Yapay Ari Kolonisi (ABC)": []
    }

    # Karsilastirma yontemlerinin sapma (%) degerlerini oku
    with open(comparison_csv, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            method = row["method"]
            if method in groups:
                groups[method].append(float(row["gap"]))

    # ABC'nin en iyi ayarinin (2-opt, limit=2000) sapma (%) degerlerini oku
    with open(abc_csv, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["move"] == "2-opt" and int(row["limit"]) == 2000:
                groups["Yapay Ari Kolonisi (ABC)"].append(float(row["gap"]))

    labels = [
        "En Yakın\nKomşu",
        "En Yakın Komşu\n+ 2-opt",
        "Genetik\nAlgoritma",
        "Yapay Arı Kolonisi\n(ABC)"
    ]

    values = [
        groups["En Yakin Komsu"],
        groups["En Yakin Komsu + 2-opt"],
        groups["Genetik Algoritma"],
        groups["Yapay Ari Kolonisi (ABC)"]
    ]

    # Kutu grafigini ciz
    plt.figure(figsize=(11, 6))

    boxes = plt.boxplot(
        values,
        patch_artist=True,
        showmeans=True
    )

    colors = ["lightcoral", "khaki", "lightblue", "lightgreen"]
    for box, color in zip(boxes["boxes"], colors):
        box.set_facecolor(color)

    plt.xticks(range(1, 5), labels)

    plt.title("KroA100 - Yöntem Karşılaştırması (10 Koşu)")
    plt.xlabel("Yöntem")
    plt.ylabel("Optimumdan sapma (%)")

    plt.axhline(
        0,
        color="green",
        linestyle="--",
        linewidth=1.5,
        label="Optimum (21282)"
    )

    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig("results/method_comparison.png", dpi=300)
    plt.close()
    print("Yontem karsilastirma grafigi kaydedildi: results/method_comparison.png")


if __name__ == "__main__":
    plot_method_comparison(
        "results/comparison_experiments.csv",
        "results/kroA100_experiments.csv"
    )
