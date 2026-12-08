class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        rank_map = {val: rank for rank, val in enumerate(sorted(set(arr)), start=1)}
        return [rank_map[x] for x in arr]