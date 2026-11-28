class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        d = {}
        for i in range(len(numbers)):
            s = target - numbers[i]
            if s in d:
                return [d[s] +1,i+1]
            d[numbers[i]]=i
