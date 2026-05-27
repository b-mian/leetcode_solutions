class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = {}
        int_counts = []
        res = []
        top_k_count = []
        for i in nums:
            hash_map[i] = 1 + hash_map.get(i, 0)
        
        for i in hash_map.keys():
            int_counts.append(hash_map[i])

        c = k
        while c != 0:
            maximum = max(int_counts)
            top_k_count.append(maximum)
            int_counts.remove(maximum)
            c -= 1

        for i in set(nums):
            if hash_map[i] in top_k_count:
                res.append(i)
        
        return res


