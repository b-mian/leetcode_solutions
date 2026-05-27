class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        l, r = len(strs)-1, len(strs)-1
        hashmap, res, subarr = {}, [], []
        count = len(strs)
        while count != 0:
            while l >= 0:
                # words are same length
                if len(strs[l]) == len(strs[r]):
                    # check if anagram
                    if sorted(strs[l]) == sorted(strs[r]):
                        subarr.append(strs[l])
                        count -= 1
                l -= 1
            res.append(subarr)
            subarr = []
            r -= 1
            l = r
        return res

            