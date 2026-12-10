class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        j=0
        k=[]
        for i in nums:
            if i==1:
                j=j+1
            else: 
                k.append(j)
                j=0    
        k.append(j)
        return max(k)