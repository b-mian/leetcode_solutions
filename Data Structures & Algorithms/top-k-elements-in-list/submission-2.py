class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap, res = {}, []
        # mapping each number to its frequency in list
        for i in nums:
            hashmap[i] = 1 + hashmap.get(i, 0)

        # to map frequencies to values
        freqs = [[] for _ in range(len(nums)+1)]
        for num, count in hashmap.items():
            freqs[count].append(num)
        
        for i in range(len(freqs)-1, 0, -1):
            for num in freqs[i]:
                res.append(num)
                if len(res) == k:
                    return res

        # Bucket Sort Algorithm -> O(n) time, O(n) space