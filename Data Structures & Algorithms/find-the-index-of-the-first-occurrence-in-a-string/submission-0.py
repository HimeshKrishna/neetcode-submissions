class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        for i in range(len(needle)):
            for j in range(len(haystack)):
                if needle[i]==haystack[i]:
                    return 0
        return -1