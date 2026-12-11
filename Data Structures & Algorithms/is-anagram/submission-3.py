class Solution:
    from collections import Counter
    def isAnagram(self, s: str, t: str) -> bool:
        frequency1 = Counter(s)
        frequency2 = Counter(t)
        return frequency1 == frequency2
            
            
        