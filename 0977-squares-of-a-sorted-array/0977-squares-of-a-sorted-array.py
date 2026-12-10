class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        # l = [0] * len(nums)
        # left = 0
        # right = len(nums)-1
        # for i in range(len(nums)-1,-1,-1):
        #     if abs(nums[left])> abs(nums[right]):
        #         l[i] = nums[left]**2
        #         left+=1
        #     else:
        #         l[i]= nums[right]**2
        #         right-=1

        # return l
        l = []
        l1 = []
        l2=[]
        for i in nums:
            if i<0:
                l1.append(i*i)
            else:
                l2.append(i*i)
        l1.reverse()
        left = 0
        right = 0
        while left<len(l1) and right < len(l2):
            if l1[left]<l2[right]:
                l.append(l1[left])
                left+=1
            else:
                l.append(l2[right])
                right+=1
        while left< len(l1):
            l.append(l1[left])
            left+=1
        while right<len(l2):
            l.append(l2[right])
            right+=1
        return l

        