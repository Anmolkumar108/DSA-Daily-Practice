class Solution(object):
    def plusOne(self, digits):
        n = len(digits)

        for i in range(n - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits

            digits[i] = 0

        return [1] + digits

sol = Solution()
test_cases = [
    [1, 2, 3],
    [4, 3, 2, 1],
    [1, 2, 9],
    [9, 9, 9],
    [9]
]

print("--- Plus One Test Results ---")
for digits in test_cases:
    result = sol.plusOne(digits.copy())
    print(f"Input: {str(digits):<15} | Output: {result}")