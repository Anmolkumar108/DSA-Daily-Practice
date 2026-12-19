class Solution(object):
    def removeElement(self, nums, val):
        write = 0

        for read in range(0, len(nums)):
            if nums[read] != val:
                nums[write] = nums[read]
                write += 1

        return write
    
sol = Solution()
nums = [3, 2, 2, 3]
val = 3
k = sol.removeElement(nums, val)

print("k (valid elements count):", k)
print("Modified nums (first k elements):", nums[:k])
print("Full nums array:", nums)