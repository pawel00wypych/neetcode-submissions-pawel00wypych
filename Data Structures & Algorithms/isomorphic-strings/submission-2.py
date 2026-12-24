class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_d = {}
        for i in range(len(s)):
            if s[i] in s_d.keys():
                if s_d[s[i]] != t[i]:
                    return False
            elif t[i] in s_d.values():
                return False
            else:
                s_d[s[i]] = t[i]
        
        return True