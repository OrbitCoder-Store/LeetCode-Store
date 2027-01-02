class Solution:
    def secondHighest(self, s: str) -> int:
        l = []
        for i in s:
            if i.isdigit():
                l.append(int(i))
        first = float("-inf")
        second = float("-inf")
        for i in l:
            if i > first:
                second = first
                first = i
            elif second < i < first:
                second = i
        return second if second!=float("-inf") else -1 