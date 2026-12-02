class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        a=list(text.split(" "))
        c=0
        for i in a:
            for j in brokenLetters:
                if j in i:
                    break
            else:
                c+=1
        return c   

        