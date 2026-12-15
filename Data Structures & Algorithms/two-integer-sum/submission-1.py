class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mydict :dict[int ,int]={}
        n=len(nums)
        for i in range (n):
            need=target-nums[i]
            if need in mydict:
                return [mydict[need] ,i]
            mydict[nums[i]]=i    
        