# read4(buf4: List[str]) -> int is provided by the judge.
class Solution:
    def __init__(self):
        pass

    def read(self, buf: List[str], n: int) -> int:
        buf4 = [''] * 4
        char_count = 0
        while char_count < n:
            res = read4(buf4)
            if res == 0:
                break
            i = 0
            while res > i:
                buf[char_count] = buf4[i]
                char_count += 1
                i += 1
                if char_count >= n:
                    break

        return char_count