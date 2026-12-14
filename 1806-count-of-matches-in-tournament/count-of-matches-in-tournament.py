class Solution:
    def numberOfMatches(self, n: int) -> int:
        return n-1
        """
        c=0
        while n>1:
            rev=n//2
            c+=rev
            n=n-rev
        return c
        """