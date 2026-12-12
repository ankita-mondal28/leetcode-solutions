class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort(key=abs)
        return abs(nums[-1] * nums[-2]) * 100_000