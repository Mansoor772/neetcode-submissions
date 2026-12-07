class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n=len(nums)
        for i in range(n):
            var=nums[i]
            nums.append(var)
        return nums    
