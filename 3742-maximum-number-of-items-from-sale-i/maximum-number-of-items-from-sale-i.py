class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        cnt = [sum(1 for fj, _ in items if fj % fi == 0) for fi, _ in items]
        mn = min(p for _, p in items)

        f = [0] * (budget + 1)
        for (_, p), c in zip(items, cnt):
            for b in range(budget, p - 1, -1):
                f[b] = max(f[b], f[b - p] + c)

        return max(f[b] + (budget - b) // mn for b in range(budget + 1))