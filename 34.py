def lower_bound(num: list[int], target: int) -> int:
    left = 0
    right = len(num) - 1
    while left <= right:
        mid = (left + right) // 2
        if num[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return left

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        start = lower_bound(nums, target)
        if start == len(nums) or nums[start] != target:
            return [-1, -1]
        end = lower_bound(nums, target + 1) - 1
        return [start, end]
