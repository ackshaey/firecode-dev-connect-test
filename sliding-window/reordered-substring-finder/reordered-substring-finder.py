# Reordered Substring Finder (Sliding window, Medium)
# https://firecode.io/problems/py/reordered-substring-finder?ref=gh

class Solution:
    def check_inclusion(self, s1: str, s2: str) -> bool:
        need = [0] * 26
        window = [0] * 26
        for char in s1:
            need[ord(char) - ord("a")] += 1
        for i in range(len(s2)):
            window[ord(s2[i]) - ord("a")] += 1
            if i >= len(s1):
                window[ord(s2[i - len(s1)]) - ord("a")] -= 1
            if window == need:
                return True
        return False
