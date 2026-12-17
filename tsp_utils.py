import math


def read_tsp(filename):
    cities = []
    reading = False

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if line == "NODE_COORD_SECTION":
                reading = True
                continue

            if line == "EOF":
                break

            if reading and line:
                parts = line.split()

                x = float(parts[1])
                y = float(parts[2])

                cities.append((x, y))

    return cities

def distance_matrix(cities):
    n = len(cities)

    matrix = [[0 for j in range(n)] for i in range(n)]

    for i in range(n):
        for j in range(n):
            distance = math.dist(cities[i], cities[j])
            matrix[i][j] = int(distance + 0.5)

    return matrix

def tour_length(tour, distances):
    total = 0

    for i in range(len(tour)):
        city1 = tour[i]
        city2 = tour[(i + 1) % len(tour)]

        total += distances[city1][city2]

    return total

def read_optimal_tour(filename):
    tour = []
    reading = False

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if line == "TOUR_SECTION":
                reading = True
                continue

            if reading:
                for value in line.split():
                    if value in ("-1", "EOF"):
                        return tour

                    tour.append(int(value) - 1)

    return tour

def swap(tour, rng):
    new_tour = tour.copy()

    i, j = rng.sample(range(len(tour)), 2)

    new_tour[i], new_tour[j] = new_tour[j], new_tour[i]

    return new_tour

def two_opt(tour, rng):
    new_tour = tour.copy()

    i, j = sorted(rng.sample(range(len(tour)), 2))

    new_tour[i:j + 1] = reversed(new_tour[i:j + 1])

    return new_tour
