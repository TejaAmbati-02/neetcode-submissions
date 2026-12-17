from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dd = defaultdict(int)

        for index, value in enumerate(nums):
            compliment = target - value

            if compliment in dd:
                return [dd[compliment], index]
            dd[value] = index