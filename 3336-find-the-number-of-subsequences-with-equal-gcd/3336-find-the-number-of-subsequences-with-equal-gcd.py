from math import gcd

class Solution:
    def subsequencePairCount(self, nums: list[int]) -> int:
        MOD = 10**9 + 7
        max_val = max(nums)

        gcd_table = [[gcd(i, j) for j in range(max_val + 1)] for i in range(max_val + 1)]

        dp = [[0] * (max_val + 1) for _ in range(max_val + 1)]
        dp[0][0] = 1

        for num in nums:
            next_dp = [row[:] for row in dp]
            g_row = gcd_table[num]

            for g1 in range(max_val + 1):
                row = dp[g1]
                ng1 = g_row[g1]
                next_row_g1 = next_dp[g1]
                next_row_ng1 = next_dp[ng1]

                for g2 in range(max_val + 1):
                    ways = row[g2]
                    if ways:
                        next_row_ng1[g2] = (next_row_ng1[g2] + ways) % MOD
                        ng2 = g_row[g2]
                        next_row_g1[ng2] = (next_row_g1[ng2] + ways) % MOD

            dp = next_dp

        return sum(dp[g][g] for g in range(1, max_val + 1)) % MOD