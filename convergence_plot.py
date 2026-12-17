import csv
import json
import os
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Grafik 2: Yakinsama Grafigi (Büşra Cankaya)
# En basarili ABC ayari (2-opt, limit=2000) icin
# 10 kosunun ortalamasi ve en iyi - en kotu araligi


def plot_convergence(filename, optimum=21282):
    histories = []

    # CSV dosyasindan en basarili ABC ayarinin (2-opt, limit=2000) gecmislerini oku
    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["move"] == "2-opt" and int(row["limit"]) == 2000:
                history = json.loads(row["history"])
                histories.append(history)

    num_runs = len(histories)
    num_iterations = len(histories[0])

    # Her iterasyon icin 10 kosunun en iyisi, en kotusu ve ortalamasini hesapla
    iterations = list(range(1, num_iterations + 1))
    mean_curve = []
    best_curve = []
    worst_curve = []

    for step in range(num_iterations):
        values = [histories[r][step] for r in range(num_runs)]
        mean_curve.append(sum(values) / num_runs)
        best_curve.append(min(values))
        worst_curve.append(max(values))

    # Grafigi ciz
    plt.figure(figsize=(11, 6))

    plt.fill_between(
        iterations,
        best_curve,
        worst_curve,
        color="royalblue",
        alpha=0.2,
        label="En iyi – en kötü aralığı (10 koşu)"
    )

    plt.plot(
        iterations,
        mean_curve,
        color="royalblue",
        linewidth=2,
        label="Ortalama en iyi tur uzunluğu"
    )

    plt.axhline(
        optimum,
        color="green",
        linestyle="--",
        linewidth=1.5,
        label=f"Optimum ({optimum})"
    )

    plt.title("KroA100 - Yapay Arı Kolonisi (2-opt, Limit=2000) Yakınsama Grafiği")
    plt.xlabel("İterasyon")
    plt.ylabel("Tur uzunluğu")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig("results/convergence_plot.png", dpi=300)
    plt.close()
    print("Yakinsama grafigi kaydedildi: results/convergence_plot.png")


if __name__ == "__main__":
    plot_convergence("results/kroA100_experiments.csv")
