import heapq
from collections import defaultdict


def main() -> None:
    count = defaultdict(int)
    max_heap = []
    res = 1

    with open("input.txt", "r", encoding="utf-8") as f:
        data = "\n".join(line.strip() for line in f)

    for line in data.splitlines():
        count[line] += 1

    for key, value in count.items():
        # (count, item) tuple
        heapq.heappush(max_heap, (-value, key))
        if len(max_heap) > 3:
            heapq.heappop(max_heap)

    top_3 = [(item, -count) for count, item in sorted(max_heap, reverse=True)]
    print(top_3)

    for count, _ in top_3:
        res *= int(count)

    print(res)


if __name__ == "__main__":
    main()
