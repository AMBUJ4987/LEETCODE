# class Solution:
#     def sortColors(self, nums: list[int]) -> None:
#         z = 0
#         o = 0
#         t = 0
#         for i in nums:
#             if i ==0:
#                 z+=1
#             if i == 1:
#                 o+=1
#             if i == 2:
#                 t+=1
#         for i in range(len(nums)):
#             if z>0:
#                 nums[i]=0
#                 z-=1
#                 continue
#             if o>0:
#                 nums[i]=1
#                 o-=1
#                 continue
#             if t>0:
#                 nums[i]=2
#                 t-=1
#                 continue


# AN approach with using 3 pointers.... 2 tbh but whatever... anywys.. purely useful if the interviewer asks for one single pass otherwise its already o(n) and o(1) space
            
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        l = 0
        m = 0
        h = len(nums)-1
        while m<=h:
            if nums[m] == 0:
                nums[l],nums[m]=nums[m],nums[l]
                l+=1
                m+=1
            elif nums[m] == 1:
                m+=1
            else:
                nums[m],nums[h]=nums[h],nums[m]
                h-=1