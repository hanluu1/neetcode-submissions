class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} #key: values at index, values: index
        for i in range(len(nums)):
            b = target - nums[i]
            if b in seen:
                return [seen[b], i]
            else:
                seen[nums[i]] = i