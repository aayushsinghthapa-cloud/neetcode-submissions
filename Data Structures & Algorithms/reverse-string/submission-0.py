class Solution:
    def reverseString(self, s: List[str]) -> None:
        length = len(s)
        for i in range(length // 2):
            s[i], s[-1-i] = s[-1-i], s[i]
