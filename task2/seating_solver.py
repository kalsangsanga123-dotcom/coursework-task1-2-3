from itertools import permutations


def is_valid_arrangement(arrangement, friends, cities):
    for i in range(len(arrangement) - 1):
        a = arrangement[i]
        b = arrangement[i + 1]

        if b in friends.get(a, set()) or a in friends.get(b, set()):
            return False

        if cities[a] == cities[b]:
            return False
    return True


def brute_force_solution(students, friends, cities):
    for arrangement in permutations(students):
        if is_valid_arrangement(arrangement, friends, cities):
            return arrangement
    return None


def heuristic_solution(students, friends, cities):
    # Sort by conflict count (more friends first, then city frequency)
    city_count = {}
    for s in students:
        city_count[cities[s]] = city_count.get(cities[s], 0) + 1

    scored = sorted(
        students,
        key=lambda s: (len(friends.get(s, set())) + city_count[cities[s]]),
        reverse=True
    )

    result = []

    for student in scored:
        placed = False
        for pos in range(len(result) + 1):
            trial = result[:pos] + [student] + result[pos:]
            if is_valid_arrangement(trial, friends, cities):
                result = trial
                placed = True
                break
        if not placed:
            return None
    return tuple(result)


if __name__ == "__main__":
    students = ["Asha", "Bikash", "Nisha", "Rohan", "Pooja"]

    friends = {
        "Asha": {"Bikash"},
        "Bikash": {"Asha", "Nisha"},
        "Nisha": {"Bikash"},
        "Rohan": set(),
        "Pooja": set()
    }

    cities = {
        "Asha": "Kathmandu",
        "Bikash": "Pokhara",
        "Nisha": "Kathmandu",
        "Rohan": "Biratnagar",
        "Pooja": "Pokhara"
    }

    print("Brute force result:")
    print(brute_force_solution(students, friends, cities))

    print("\nHeuristic result:")
    print(heuristic_solution(students, friends, cities))