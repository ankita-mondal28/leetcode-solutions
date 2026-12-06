import bisect


class Solution:
    def pathExistenceQueries(
        self, n: int, nums: list[int], maxDiff: int, queries: list[list[int]]
    ) -> list[int]:
        if n == 0:
            return []

        order = sorted(range(n), key=lambda i: nums[i])
        vals = [nums[i] for i in order]
        pos = [0] * n
        for sorted_idx, orig_idx in enumerate(order):
            pos[orig_idx] = sorted_idx

        # Component IDs: adjacent sorted elements are connected iff diff <= maxDiff
        comp = [0] * n
        for i in range(1, n):
            comp[i] = comp[i - 1] + (1 if vals[i] - vals[i - 1] > maxDiff else 0)

        max_bit = max(1, (n).bit_length())
        up_r = [[0] * n for _ in range(max_bit)]
        up_l = [[0] * n for _ in range(max_bit)]

        # Farthest right and left indices reachable in 1 hop
        for i in range(n):
            up_r[0][i] = bisect.bisect_right(vals, vals[i] + maxDiff) - 1
            up_l[0][i] = bisect.bisect_left(vals, vals[i] - maxDiff)

        for k in range(1, max_bit):
            prev_r = up_r[k - 1]
            prev_l = up_l[k - 1]
            cur_r = up_r[k]
            cur_l = up_l[k]
            for i in range(n):
                cur_r[i] = prev_r[prev_r[i]]
                cur_l[i] = prev_l[prev_l[i]]

        ans: list[int] = []
        for u, v in queries:
            if u == v:
                ans.append(0)
                continue

            pu, pv = pos[u], pos[v]
            if comp[pu] != comp[pv]:
                ans.append(-1)
                continue

            steps = 0
            curr = pu
            if pu < pv:
                for k in range(max_bit - 1, -1, -1):
                    nxt = up_r[k][curr]
                    if nxt < pv:
                        curr = nxt
                        steps += 1 << k
                ans.append(steps + 1)
            else:
                for k in range(max_bit - 1, -1, -1):
                    nxt = up_l[k][curr]
                    if nxt > pv:
                        curr = nxt
                        steps += 1 << k
                ans.append(steps + 1)

        return ans