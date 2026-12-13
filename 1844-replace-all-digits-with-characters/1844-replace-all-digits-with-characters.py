class Solution:
    def replaceDigits(self, s: str) -> str:
        l = list(s)
        z ='abcdefghijklmnopqrstuvwxyz'
        for i,n in enumerate(l):
            if n in z:
                continue
            l[i]= chr(ord(l[i-1])+ int(n))
        s = ''.join(l)
        return s


        