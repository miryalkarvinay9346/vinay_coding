class Solution:
    def minCosts(self, cost: List[int]) -> List[int]:
        n=len(cost)
        a=[float("inf")]*n
        a[0]=cost[0]
        for i in range(1,n):
            a[i]=min(a[i-1],cost[i])
        return a