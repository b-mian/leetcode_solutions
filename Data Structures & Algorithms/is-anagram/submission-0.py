class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_map = {}

        if len(s) != len(t):
            return False

        for i in s:
            if i not in hash_map.keys():
                hash_map[i] = 1
            else:
                hash_map[i] += 1

        for c in t:
            if c in hash_map.keys():
                if hash_map[c] >= 1:
                    hash_map[c] -= 1
                else:
                    return False
            else:
                return False

        return True

            