# Is Unique (String, Easy)
# https://firecode.io/problems/py/is-unique?ref=gh

class Solution:
    def are_all_ascii_characters_unique(self, string):
        seen = set()
        for char in string:
            if char in seen:
                return False
            seen.add(char)
        return True
