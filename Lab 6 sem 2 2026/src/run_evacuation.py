from evacuation import evacuation_time


def main():
    n = 5
    edges = [
        (0, 1, 4),
        (1, 2, 3),
        (2, 3, 2),
        (3, 4, 5)
    ]
    shelters = [0, 4]

    dist, mx = evacuation_time(n, edges, shelters)

    print("Distances:", dist)
    print("Max time:", mx)


if __name__ == "__main__":
    main()