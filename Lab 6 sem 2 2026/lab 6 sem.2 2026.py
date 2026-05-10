from itertools import combinations

def solve():
    N = 6
    B = 3
    data = [
        "YNN",
        "YNY",
        "YNY",
        "NYY",
        "NYY",
        "NYN"
    ]


    beers = []
    for j in range(B):
        mask = 0
        for i in range(N):
            if data[i][j] == 'Y':
                mask |= (1 << i)
        beers.append(mask)

    full = (1 << N) - 1

    for k in range(1, B + 1):
        for combo in combinations(range(B), k):
            cover = 0
            for b in combo:
                cover |= beers[b]

            if cover == full:
                print(k)
                return

    print(B)

solve()