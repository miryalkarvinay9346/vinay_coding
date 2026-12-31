class Solution:
    def sortVowels(self, s: str) -> str:
        org=list(s)
        a=[False]*len(s)
        k=""
        for i in range(len(s)):
            if s[i] in "AEIOUaeiou":
                k+=s[i]
                a[i]=True
        k=list(k)
        k.sort()
        j=0
        for i in range(len(s)):
            if a[i]==True:
                org[i]=k[j]
                j+=1
        return "".join(org)