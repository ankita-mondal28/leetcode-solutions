class Solution:
    def sequentialDigits(self, low: int, high: int) -> list[int]:
        digits = "123456789"
        res = []
        min_len, max_len = len(str(low)), len(str(high))

        for length in range(min_len, max_len + 1):
            for start in range(10 - length):
                num = int(digits[start : start + length])
                if num > high:
                    return res
                if num >= low:
                    res.append(num)

        return res