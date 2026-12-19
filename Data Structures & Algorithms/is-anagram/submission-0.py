class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        L=sorted(s)
        G=sorted(t)
        for i in L:
            
            
            if  L==G:
                    return True
            return False            