class Solution:
    def secondHighest(self, s: str) -> int:
        num = set()
        for c in s:
            if "0" <= c <= "9": num.add(c)
        if len(num) < 2: return -1
        num = sorted(num)
        return int(num[-2])