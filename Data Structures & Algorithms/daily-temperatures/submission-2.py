class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        for i in range(len(temperatures)):
            curr = i + 1
            while curr < len(temperatures) and temperatures[curr] <= temperatures[i]:
                curr += 1
            if curr >= len(temperatures):
                res[i] = 0
            else:
                res[i] = curr - i
        return res


