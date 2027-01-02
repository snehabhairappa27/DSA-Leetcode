class Solution:
    def secondHighest(self, s: str) -> int:
        s1 = set()

        for ch in s:
            if ch.isdigit():
                s1.add(int(ch))

        res = sorted(s1, reverse = True)

        if len(res) > 1:
            return res[1]

        else:
            return -1

        