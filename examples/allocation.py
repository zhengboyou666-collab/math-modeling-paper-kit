"""A tiny, synthetic allocation problem with a verifiable baseline."""

from itertools import product

DEMAND = (5, 4, 3)
PENALTY = (5, 3, 2)
STOCK = 8


def feasible(allocation):
    return sum(allocation) <= STOCK and all(
        0 <= served <= demand for served, demand in zip(allocation, DEMAND)
    )


def cost(allocation):
    return sum(
        price * (demand - served)
        for served, demand, price in zip(allocation, DEMAND, PENALTY)
    )


def main():
    baseline = (3, 3, 2)
    candidates = product(*(range(demand + 1) for demand in DEMAND))
    best = min(filter(feasible, candidates), key=cost)
    assert feasible(baseline) and feasible(best)
    print(f"baseline={baseline}, unmet penalty={cost(baseline)}")
    print(f"optimal={best}, unmet penalty={cost(best)}")
    print("Scope: optimum among all feasible integer allocations for this toy input.")


if __name__ == "__main__":
    main()
