class Solution:
    def isDecomposable(self, s: str) -> bool:
        two_c_sub = 0
        if len(s) < 2:
            return False

        prev_c = s[0]
        ch_c = 1
        for i in range(1,len(s)):
            if ch_c == 3:
                ch_c = 1
            elif prev_c == s[i]:
                ch_c += 1
            elif ch_c < 2 or ch_c > 3:
                return False
            elif ch_c == 2:
                two_c_sub += 1
                ch_c = 1
            else:
                False
            prev_c = s[i]

        if ch_c == 2:
            two_c_sub += 1
        elif ch_c == 1:
            return False

        return True if two_c_sub == 1 else False