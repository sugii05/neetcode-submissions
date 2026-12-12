class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        hashtable = {}
        for i in range(n):
            c = target - nums[i]
            if c in hashtable:
                return [hashtable[c],i]
            else:
                hashtable[nums[i]] = i
    

