class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict1 = {}
        n = len(nums)
        for i in range(n):
            remaining = target - nums[i]
            if remaining in dict1:
                return (dict1[remaining],i)
            else:
                dict1[nums[i]] = i
 