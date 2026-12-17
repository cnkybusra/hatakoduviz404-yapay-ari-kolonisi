import random
from tsp_utils import tour_length, swap, two_opt

# Yapay Ari Kolonisi (ABC) Algoritmasi
# Gezgin Satici Problemi (TSP)

def create_random_tour(n_cities, rng):
    tour = list(range(n_cities))
    rng.shuffle(tour)
    return tour

def initialize_population(n_cities, food_sources, rng):
    population = []

    for i in range(food_sources):
        tour = create_random_tour(n_cities, rng)
        population.append(tour)

    return population

def calculate_fitness(length):
    return 1 / (1 + length)
def evaluate_population(population, distances):
    lengths = []
    fitness_values = []

    for tour in population:
        length = tour_length(tour, distances)
        fitness = calculate_fitness(length)

        lengths.append(length)
        fitness_values.append(fitness)

    return lengths, fitness_values
def generate_neighbor(tour, move_type, rng):
    if move_type == "swap":
        return swap(tour, rng)

    elif move_type == "2-opt":
        return two_opt(tour, rng)

    else:
        raise ValueError("Gecersiz hamle turu")


def employed_bees(population, lengths, trials,
                  distances, move_type, rng):

    for i in range(len(population)):

        new_tour = generate_neighbor(
            population[i], move_type, rng
        )

        new_length = tour_length(new_tour, distances)

        if new_length < lengths[i]:
            population[i] = new_tour
            lengths[i] = new_length
            trials[i] = 0

        else:
            trials[i] += 1

    return population, lengths, trials
def onlooker_bees(population, lengths, trials,
                  distances, move_type, rng):

    for _ in range(len(population)):

        fitness_values = [
            calculate_fitness(length)
            for length in lengths
        ]

        i = rng.choices(
            range(len(population)),
            weights=fitness_values,
            k=1
        )[0]

        new_tour = generate_neighbor(
            population[i], move_type, rng
        )

        new_length = tour_length(new_tour, distances)

        if new_length < lengths[i]:
            population[i] = new_tour
            lengths[i] = new_length
            trials[i] = 0

        else:
            trials[i] += 1

    return population, lengths, trials
def scout_bees(population, lengths, trials,
               distances, limit, rng):

    for i in range(len(population)):

        if trials[i] >= limit:

            new_tour = create_random_tour(
                len(distances), rng
            )

            population[i] = new_tour
            lengths[i] = tour_length(
                new_tour, distances
            )

            trials[i] = 0

    return population, lengths, trials
def artificial_bee_colony(distances, food_sources=20,
                          iterations=1000, limit=100,
                          move_type="2-opt", seed=42):

    rng = random.Random(seed)

    n_cities = len(distances)

    population = initialize_population(
        n_cities, food_sources, rng
    )

    lengths, _ = evaluate_population(
        population, distances
    )

    trials = [0] * food_sources

    best_index = lengths.index(min(lengths))
    best_tour = population[best_index].copy()
    best_length = lengths[best_index]

    history = []

    for iteration in range(iterations):

        # 1. Isci arilar
        population, lengths, trials = employed_bees(
            population, lengths, trials,
            distances, move_type, rng
        )

        # 2. Gozcu arilar
        population, lengths, trials = onlooker_bees(
            population, lengths, trials,
            distances, move_type, rng
        )

        # Kasif arilardan once en iyi rotayi koru
        current_best = lengths.index(min(lengths))

        if lengths[current_best] < best_length:
            best_length = lengths[current_best]
            best_tour = population[current_best].copy()

        # 3. Kasif arilar
        population, lengths, trials = scout_bees(
            population, lengths, trials,
            distances, limit, rng
        )

        # En iyi sonucu tekrar kontrol et
        current_best = lengths.index(min(lengths))

        if lengths[current_best] < best_length:
            best_length = lengths[current_best]
            best_tour = population[current_best].copy()

        # Iterasyon gecmisini kaydet
        history.append(best_length)

    return best_tour, best_length, history