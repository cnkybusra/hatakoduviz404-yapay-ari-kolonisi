import time

from tsp_utils import read_tsp, distance_matrix
from abc_algorithm import artificial_bee_colony
from best_tour_plot import plot_best_tour

cities = read_tsp("data/kroA100.tsp")
distances = distance_matrix(cities)

optimum = 21282

start = time.perf_counter()

best_tour, best_length, history = artificial_bee_colony(
    distances,
    food_sources=20,
    iterations=10000,
    limit=1000,
    move_type="2-opt",
    seed=42
)

elapsed = time.perf_counter() - start

gap = (best_length - optimum) / optimum * 100

print("Veri seti: KroA100")
print("En iyi rota:", best_tour)
print("En iyi tur uzunlugu:", best_length)
print("Optimum:", optimum)
print("Optimumdan sapma (%):", round(gap, 2))
print("Ilk iterasyon:", history[0])
print("Son iterasyon:", history[-1])
print("Sure:", round(elapsed, 4), "saniye")

# En iyi tur grafigini olustur
plot_best_tour(
    cities,
    best_tour,
    best_length,
    optimum=21282,
    filename="best_tour_test.png"
)