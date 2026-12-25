class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_d = {}
        t_d = {}
        for i in range(len(s)):
            if s[i] in s_d and s_d[s[i]] != t[i]:
                return False
            elif t[i] in t_d and t_d[t[i]] != s[i]:
                return False
            else:
                s_d[s[i]] = t[i]
                t_d[t[i]] = s[i]
        return True