class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        start = None
        a, b = newInterval
        i = 0
        while i < len(intervals):
            c, d = intervals[i]

            # --- have not crossed newInterval ---
            if start is None:

                # entirely before newInterval: leave untouched
                if d < a:
                    i += 1
                    continue

                # if newInterval in a gap
                if c > b:
                    intervals.insert(i, newInterval)
                    return intervals

                # overlaps current (covers "newInterval inside cur" too): merge into it
                start = min(c, a)
                intervals[i] = [start, max(d, b)]
                i += 1
                continue

            # --- merging phase ---

            # ends at gap
            if c > b:
                break

            # swallowed or ends inside cur: fold into the merged interval
            intervals[i - 1][1] = max(intervals[i - 1][1], d)
            intervals.pop(i)

        # never overlapped anything (goes at the end)
        if start is None:
            intervals.append(newInterval)
        return intervals