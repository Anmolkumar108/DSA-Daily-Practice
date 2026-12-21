class Solution(object):
    def searchInsert(self, nums, target):
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return left

sol = Solution()
nums = [1, 3, 4, 5]
target = 2
k = sol.searchInsert(nums, target)

nums.insert(k, target)
print("Updated List:", nums)
print("Search Insert Position:", k)

