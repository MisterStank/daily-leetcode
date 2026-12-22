class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = dict()
        for c in s:
            if c not in count:
                count[c] = 1
            else:
                count[c] += 1
        alpha = sorted(count.items(), key= lambda x:x[1])
        if k > len(alpha): return 0
        alpha = alpha[:len(alpha)-k]
        result = 0
        for x,y in alpha:
            result += y
        return result