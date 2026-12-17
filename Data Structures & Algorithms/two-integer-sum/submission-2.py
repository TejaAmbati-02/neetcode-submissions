from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dd = defaultdict(int)
        for value in nums:
            if value not in dd:
                dd[value] += 1

        for value in dd:
            if target - value in dd:
                return [nums.index(value), nums.index(target - value)]
        