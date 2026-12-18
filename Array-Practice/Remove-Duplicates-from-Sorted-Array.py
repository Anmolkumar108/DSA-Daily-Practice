class Solution(object):
    def removeDuplicates(self, nums: list[int]) -> int:
        write = 0

        for read in range(1, len(nums)):
            if nums[read] != nums[write]:
                write += 1
                nums[write] = nums[read]

        return write + 1


nums = [10, 10, 20, 20, 30]
sol = Solution()
k = sol.removeDuplicates(nums)

print("k =", k)
print("nums (first k) =", nums[:k])