class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if not temperatures:
            return []

        n = len(temperatures)
        out = [0] * n
        s = [] 

        for i in range(n):
            while s and temperatures[i] > s[-1][1]:
                top_i, top_val = s.pop()
                out[top_i] = i - top_i
            s.append((i, temperatures[i]))
            # print(s)
            # print(out)
            # print()
        return out