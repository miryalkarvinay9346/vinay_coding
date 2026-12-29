class Solution:
    def maxWidthOfVerticalArea(self, points: list[list[int]]) -> int:
        a=[]
        for i in points:
            a.append(i[0])
        a.sort()
        c=0
        for i in range(1,len(a)):
            d=a[i]-a[i-1]
            c=max(c,d)
        return c