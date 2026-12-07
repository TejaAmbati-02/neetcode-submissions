class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dd = {}

        for i, value in enumerate(nums):
            complement = target - value

            if complement in dd:
                return [dd[complement], i]

            dd[value] = i
