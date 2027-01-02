class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        a={}
        c=[]
        for i in nums:
            if i in a:
                a[i]+=1
            else:
                a[i]=1
            if a[i]>len(nums)//3:
                c.append(i)
        return list(set(c))