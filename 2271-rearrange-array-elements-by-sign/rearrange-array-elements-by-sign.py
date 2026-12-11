class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        n=len(nums)
        pos=[]
        neg=[]
        a=[]
        for i in nums:
            if  i>0:
                pos.append(i)
            else:
                neg.append(i)
        for i in range(n//2):
            a.append(pos[i])
            a.append(neg[i])
        return a