class Solution:
    def numberOfMatches(self, n: int) -> int:
        c=0
        while n>1:
            rev=n//2
            c+=rev
            n=n-rev
        return c