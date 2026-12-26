class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        l=[]
        e=[]
        g=[]
        for i in nums:
            if i<pivot:
                l.append(i)
            elif i==pivot:
                e.append(i)
            else:
                g.append(i)
        return l+e+g