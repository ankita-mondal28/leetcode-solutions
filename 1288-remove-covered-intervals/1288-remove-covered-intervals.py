class Solution:
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], -x[1]))

        remaining = 0
        max_right = 0

        for _, right in intervals:
            if right > max_right:
                remaining += 1
                max_right = right

        return remaining