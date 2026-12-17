# Büşra Cankaya'nin tum kodlarini tek seferde calistiran ana dosya
# Calistirmak icin: python main.py
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from tsp_utils import read_tsp, distance_matrix, read_optimal_tour, tour_length
from comparison_experiments import (
    run_comparison_experiments,
    save_csv,
    build_summary_table
)
from convergence_plot import plot_convergence
from comparison_plot import plot_method_comparison


def main():
    print("==========================================")
    print("1. KroA100 Optimal Tur Dogrulamasi")
    print("==========================================")
    cities = read_tsp("data/kroA100.tsp")
    distances = distance_matrix(cities)
    opt_tour = read_optimal_tour("data/kroA100.opt.tour")
    opt_length = tour_length(opt_tour, distances)
    print(f"KroA100 sehir sayisi: {len(cities)} | Optimal tur uzunlugu: {opt_length}")

    print("\n==========================================")
    print("2. Karsilastirma Deneyleri Calistiriliyor")
    print("==========================================")
    results = run_comparison_experiments()
    save_csv(results, "results/comparison_experiments.csv")

    summary = build_summary_table(results, "results/kroA100_experiments.csv")
    save_csv(summary, "results/method_comparison_summary.csv")

    print("\n--- OZET KARSILASTIRMA TABLOSU (KroA100, Optimum=21282) ---")
    for row in summary:
        print(
            f"{row['method']:26s} | En iyi: {row['best']} | "
            f"Ort: {row['mean']:8.2f} | Std: {row['std']:7.2f} | "
            f"Sapma: %{row['mean_gap']:5.2f} | Sure: {row['mean_time']:.4f}s"
        )

    print("\n==========================================")
    print("3. Grafikler Uretiliyor (Grafik 2 ve 4)")
    print("==========================================")
    plot_convergence("results/kroA100_experiments.csv")
    plot_method_comparison(
        "results/comparison_experiments.csv",
        "results/kroA100_experiments.csv"
    )

    print("\nTum adimlar basariyla tamamlandi! Grafikler results/ klasorunde hazir.")


if __name__ == "__main__":
    main()
