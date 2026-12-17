import random
from tsp_utils import tour_length

# Karsilastirma Algoritmalari (Büşra Cankaya)
# 1. En Yakin Komsu (Nearest Neighbor - NN)
# 2. En Yakin Komsu + 2-opt Yerel Arama (NN + 2-opt)
# 3. Derste Yazilan Genetik Algoritma (GA)


def nearest_neighbor(distances, start=0):
    """
    Verilen baslangic sehrinden baslayarak her adimda
    henuz ziyaret edilmemis en yakin sehre gider.
    """
    n = len(distances)
    tour = [start]
    unvisited = [city for city in range(n) if city != start]

    while unvisited:
        current_city = tour[-1]
        nearest_city = unvisited[0]

        for city in unvisited:
            if distances[current_city][city] < distances[current_city][nearest_city]:
                nearest_city = city

        tour.append(nearest_city)
        unvisited.remove(nearest_city)

    return tour


def two_opt_local_search(tour, distances):
    """
    Tam 2-opt yerel aramasi:
    Turdaki kesisen veya uzun iki kenari bulup aradaki parcayi ters cevirir.
    Bir tam taramada hic iyilesme olmayana kadar devam eder.
    """
    best_tour = tour.copy()
    n = len(best_tour)
    improved = True

    while improved:
        improved = False

        for i in range(n - 1):
            # i == 0 iken son kenar ilk kenarla bitisik oldugu icin atlanir
            last_j = n - 2 if i == 0 else n - 1

            for j in range(i + 2, last_j + 1):
                a = best_tour[i]
                b = best_tour[i + 1]
                c = best_tour[j]
                d = best_tour[0] if j + 1 == n else best_tour[j + 1]

                # Eski iki kenarin toplami ile yeni iki kenarin toplami karsilastirilir
                old_edges = distances[a][b] + distances[c][d]
                new_edges = distances[a][c] + distances[b][d]

                if new_edges < old_edges:
                    # i+1 ile j arasindaki alt turu ters cevir
                    best_tour[i + 1 : j + 1] = reversed(best_tour[i + 1 : j + 1])
                    improved = True

    return best_tour


def nearest_neighbor_two_opt(distances, start=0):
    """
    Once En Yakin Komsu ile baslangic turu uretir,
    ardindan 2-opt yerel aramasi ile turu iyilestirir.
    """
    initial_tour = nearest_neighbor(distances, start=start)
    improved_tour = two_opt_local_search(initial_tour, distances)
    return improved_tour


# ---------------------------------------------------------
# Derste Yazilan Genetik Algoritma (GA) Fonksiyonlari
# ---------------------------------------------------------

def random_tour(n_cities, rng):
    """Rastgele gecerli bir tur (sehir permutasyonu) olusturur."""
    tour = list(range(n_cities))
    rng.shuffle(tour)
    return tour


def tournament_selection(population, lengths, k, rng):
    """
    Turnuva secimi: populasyondan rastgele k aday secer,
    tur uzunlugu en kisa olani dondurur.
    """
    candidates = rng.sample(range(len(population)), k)
    winner = candidates[0]

    for idx in candidates:
        if lengths[idx] < lengths[winner]:
            winner = idx

    return population[winner]


def order_crossover(parent1, parent2, rng):
    """
    Sirali caprazlama (Order Crossover - OX):
    Birinci ebeveynden rastgele bir [a..b] parcasi alinir,
    kalan sehirler ikinci ebeveynin sirasina gore yerlestirilir.
    """
    n = len(parent1)
    a, b = sorted(rng.sample(range(n), 2))

    child = [None] * n
    for i in range(a, b + 1):
        child[i] = parent1[i]

    # Hizli kontrol icin cocuga eklenen sehirleri kumede tut
    in_child = set(child[a : b + 1])

    # Dairesel okuma sirasi: b+1'den sona, sonra bastan b'ye kadar
    reading_order = list(range(b + 1, n)) + list(range(0, b + 1))

    remaining = [parent2[i] for i in reading_order if parent2[i] not in in_child]

    k = 0
    for i in reading_order:
        if child[i] is None:
            child[i] = remaining[k]
            k += 1

    return child


def inversion_mutation(tour, rng):
    """
    Ters cevirme (inversion) mutasyonu:
    Turdaki rastgele iki konum arasindaki parcayi ters cevirir.
    """
    i, j = sorted(rng.sample(range(len(tour)), 2))
    tour[i : j + 1] = reversed(tour[i : j + 1])


def genetic_algorithm(distances, pop_size=100, generations=1000,
                      pc=0.9, pm=0.5, k=5, elite=2, seed=1):
    """
    Derste yazilan TSP Genetik Algoritmasi:
    - Turnuva secimi
    - Sirali caprazlama (OX)
    - Ters cevirme (inversion) mutasyonu
    - Elitizm
    """
    rng = random.Random(seed)
    n = len(distances)

    # Baslangic populasyonu
    population = [random_tour(n, rng) for _ in range(pop_size)]

    history = []  # Her nesildeki en iyi tur uzunlugu

    for gen in range(generations + 1):
        # 1. Degerlendirme
        lengths = [tour_length(tour, distances) for tour in population]

        # 2. Siralama (en kisa tur basa gelir)
        pairs = sorted((lengths[i], i) for i in range(pop_size))
        best_index = pairs[0][1]

        # 3. Yakinsama gecmisini kaydet
        history.append(lengths[best_index])

        if gen == generations:
            break

        # 4. Elitizm: en iyi turlari dogrudan yeni nesle aktar
        new_population = [population[pairs[e][1]].copy() for e in range(elite)]

        # 5. Yeni nesli doldur
        while len(new_population) < pop_size:
            p1 = tournament_selection(population, lengths, k, rng)
            p2 = tournament_selection(population, lengths, k, rng)

            if rng.random() < pc:
                child = order_crossover(p1, p2, rng)
            else:
                child = p1.copy()

            if rng.random() < pm:
                inversion_mutation(child, rng)

            new_population.append(child)

        population = new_population

    return population[best_index], lengths[best_index], history


if __name__ == "__main__":
    # Hizli dogrulama testi: berlin52 (optimum = 7542)
    from tsp_utils import read_tsp, distance_matrix

    cities = read_tsp("data/berlin52.tsp")
    distances = distance_matrix(cities)
    optimum = 7542

    nn_tour = nearest_neighbor(distances, start=0)
    nn_len = tour_length(nn_tour, distances)

    nn2_tour = nearest_neighbor_two_opt(distances, start=0)
    nn2_len = tour_length(nn2_tour, distances)

    ga_tour, ga_len, _ = genetic_algorithm(distances, seed=1)

    # Gecerli permutasyon kontrolu
    n_cities = len(cities)
    assert sorted(nn_tour) == list(range(n_cities))
    assert sorted(nn2_tour) == list(range(n_cities))
    assert sorted(ga_tour) == list(range(n_cities))

    print(f"Berlin52 dogrulama sonuclari (optimum = {optimum}):")
    print(f"  En Yakin Komsu (start=0) : {nn_len} (sapma: %{(nn_len - optimum) / optimum * 100:.2f})")
    print(f"  NN + 2-opt (start=0)     : {nn2_len} (sapma: %{(nn2_len - optimum) / optimum * 100:.2f})")
    print(f"  Genetik Algoritma (s=1)  : {ga_len} (sapma: %{(ga_len - optimum) / optimum * 100:.2f})")
