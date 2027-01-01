class Solution:
    def reverseByType(self, s: str) -> str:
        k=""
        a=""
        b=""
        for i in s:
            if i.isalpha():
                a+=i
            else:
                b+=i
        a=a[::-1]
        b=b[::-1]
        x,y=0,0
        for i in range(len(s)):
            if s[i].isalpha():
                k+=a[x]
                x+=1
            else:
                k+=b[y]
                y+=1
        return k
        