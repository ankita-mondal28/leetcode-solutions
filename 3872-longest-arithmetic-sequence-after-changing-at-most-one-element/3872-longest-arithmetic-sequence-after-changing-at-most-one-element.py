from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n

        left = [2] * n
        left[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        right = [2] * n
        right[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(max(left), right[1] + 1, left[n - 2] + 1)

        for i in range(1, n - 1):
            ans = max(ans, left[i - 1] + 1, right[i + 1] + 1)

            diff = nums[i + 1] - nums[i - 1]
            if diff % 2 == 0:
                d = diff // 2
                left_len = (
                    left[i - 1]
                    if (i >= 2 and nums[i - 1] - nums[i - 2] == d)
                    else 1
                )
                right_len = (
                    right[i + 1]
                    if (i <= n - 3 and nums[i + 2] - nums[i + 1] == d)
                    else 1
                )
                ans = max(ans, left_len + 1 + right_len)

        return ans