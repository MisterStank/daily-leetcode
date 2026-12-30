class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        distinct = []
        for x in arr:
            if arr.count(x) == 1:
                distinct.append(x)
        if k > len(distinct): return ""
        return distinct[k-1]