class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        z=0
        res=[]
        for i in nums:
            m = abs(i)
            z = max(m,z)

        l = [0]* (z+1)
        for i in nums:
            if i ==0:
                l[0]+=1
                continue
            s =abs(i)
            l[s] += s
        if l[0]!=0:
            res.extend([0] * l[0])

        for i in range(len(l)):
            if i == 0:
                continue
            if l[i]==0:
                continue
            if l[i] ==i:
                res.append(l[i]*l[i])
            else:
                res.extend([i*i]*(l[i]//i))
        return res
            