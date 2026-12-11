class Solution:
    def isDecomposable(self, s: str) -> bool:
        two_c_sub = 0
        if len(s) < 2:
            return False

        prev_c = s[0]
        ch_c = 1
        for i in range(1,len(s)):
            if prev_c == s[i]:
                ch_c += 1
            else:
                rem = ch_c % 3
                if rem == 1:
                    return False
                elif rem == 2:
                    two_c_sub += 1
                    if two_c_sub > 1:
                        return False
                ch_c = 1
            prev_c = s[i]

        rem = ch_c % 3
        if rem == 2:
            two_c_sub += 1
        elif rem == 1:
            return False

        return True if two_c_sub == 1 else False