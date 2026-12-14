# class Solution:
#     def threeSum(self, nums):
#         ans = []
#         nums.sort()
#         for i in range(len(nums)):
#             if nums[i]>0:
#                 break
#             if i >0 and nums[i]==nums[i-1]:
#                 continue
#             l = i+1
#             r = len(nums)-1
#             while l<r:
#                 s = nums[i]+nums[l]+nums[r]
#                 if s <0:
#                     l+=1
#                 elif s >0:
#                     r-=1
#                 else:
#                     ans.append([nums[i],nums[l],nums[r]])
#                     l+=1
#                     while l<r and nums[l]==nums[l-1]:
#                         l+=1
#         return ans



class Solution:
    def threeSum(self, nums):
        id = 0
        nums.sort()
        li = []
        while id<len(nums):
            if nums[id]>0:
                break
            if id > 0 and nums[id]==nums[id-1]:
                id+=1
                continue
            s = nums[id]
            l = id+1
            r = len(nums)-1
            while l<r:
                x = s+ nums[l]+nums[r]
                if x>0:
                    r-=1
                elif x<0:
                    l+=1
                else:
                    li.append([nums[id],nums[l],nums[r]])
                    l+=1
                    while l<r and nums[l]==nums[l-1]:
                        l+=1
            id+=1
        return li
                













