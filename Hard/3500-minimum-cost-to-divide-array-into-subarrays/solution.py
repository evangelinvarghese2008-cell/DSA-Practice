class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        N = [0, *accumulate(nums)]  # N[i] = sum(nums[:i])
        S = [*accumulate(cost[::-1])][::-1]  # S[i] = sum(cost[i:])

        hull, head, dp = [], 0, 0  # lines (x, m, b): y = m * x + b is the lowest one from this x
        for i in range(n):
            m, b, at = S[i], dp + (k - N[i]) * S[i], 0  # start i as a line
            while hull and (at := -((hull[-1][2] - b) // (hull[-1][1] - m))) <= hull[-1][0]:
                hull.pop()  # the new line gets below the last one before it ever wins
            hull.append((at, m, b))

            x = N[i + 1]
            while head + 1 < len(hull) and hull[head + 1][0] <= x:
                head += 1  # the next line has taken over
            _, m, b = hull[head]
            dp = m * x + b

        return dp
        
