import heapq


def min_total_cost(cables: list[int]) -> int:
    # Мінімальні загальні витрати об'єднання кабелів
    if len(cables) <= 1:
        return 0

    heap = cables.copy()
    heapq.heapify(heap)

    total_cost = 0
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost = a + b
        total_cost += cost
        heapq.heappush(heap, cost)

    return total_cost


def main() -> None:
    cables = [2, 6, 4, 9, 3]
    result = min_total_cost(cables)
    print(f"Мінімальні загальні витрати: {result}")


if __name__ == "__main__":
    main()