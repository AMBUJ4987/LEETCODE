class Solution:
    def sortColors(self, nums: list[int]) -> None:
        z = 0
        o = 0
        t = 0
        for i in nums:
            if i ==0:
                z+=1
            if i == 1:
                o+=1
            if i == 2:
                t+=1
        for i in range(len(nums)):
            if z>0:
                nums[i]=0
                z-=1
                continue
            if o>0:
                nums[i]=1
                o-=1
                continue
            if t>0:
                nums[i]=2
                t-=1
                continue

            

        """
        Do not return anything, modify nums in-place instead.
        """
        