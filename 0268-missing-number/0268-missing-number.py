class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        total = sum(nums)
        n = 0
        for i in range(len(nums)):
            n = n+1
        missingNumber =  n*(n+1)//2 -total
        return missingNumber  


        