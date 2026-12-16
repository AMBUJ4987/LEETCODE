
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        l = [1] * n
        r = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                l[i] = l[i-1] + 1
        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                r[i] = r[i+1] + 1
        res = min(n, max(l)+1)
        for i in range(1, n-1):
            if nums[i-1] <= nums[i+1]:
                res = max(res, l[i-1] + r[i+1] + 1)
        return res
