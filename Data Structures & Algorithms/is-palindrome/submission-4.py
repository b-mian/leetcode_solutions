class Solution:
    def isPalindrome(self, s: str) -> bool:
        valid_chars = "abcdefghijklmnopqrstuvwxyz1234567890"
        joined = ""
        for i in s:
            if i.lower() in valid_chars:
                joined += i.lower()
        L, R = 0, len(joined)-1
        while L <= R:
            if joined[L].lower() != joined[R].lower():
                return False
            L += 1
            R -= 1
        return True

    # Time: O(36*n) + O(n) which simplifies to O(n)
    # Space: O(26) + O(n) which simplified to O(n)