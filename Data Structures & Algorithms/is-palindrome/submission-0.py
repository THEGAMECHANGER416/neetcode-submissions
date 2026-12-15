class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_str = ""
        rev_str = ""
        for ch in s:
            if ch.isalnum():
                new_str+=ch.lower()
                rev_str=ch.lower()+rev_str
        return rev_str == new_str