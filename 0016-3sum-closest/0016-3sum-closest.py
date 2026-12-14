
class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        x = float('inf')
        nums.sort()

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            l = i+1
            r = len(nums)-1

            while l < r:
                s = nums[i] + nums[l] + nums[r]
                z = abs(target-s)

                if z < abs(target-x):
                    x = s

                if s == target:
                    return s

                elif s > target:
                    r -= 1

                else:
                    l += 1

        return x
