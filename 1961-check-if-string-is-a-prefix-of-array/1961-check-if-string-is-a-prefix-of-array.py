class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        c = ''
        for i in words:
            c+=i
            if c==s:
                return True
        return False
        