class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = "".join(c.lower() for c in s if c.isalnum())
        for i in range(len(clean)):
            if clean[i] != clean[-i-1]:
                return False
        return True