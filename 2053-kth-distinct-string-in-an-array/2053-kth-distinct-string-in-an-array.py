class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        from collections import Counter
        c = Counter(arr)
        us = []
        for i,j in c.items():
            if j < 2:
                us.append(i)
        try:
            return us[k-1]
        except IndexError:
            return ""