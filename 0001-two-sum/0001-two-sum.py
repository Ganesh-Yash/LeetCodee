class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        di={}
        for i,num in enumerate(nums):
            d=target-num
            if d in di:
                return [di[d],i]
            di[num]=i
        return [-1,-1]
