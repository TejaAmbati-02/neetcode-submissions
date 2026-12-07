class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * (2 * n)

        for index in range(0, n):
            ans[index] = nums[index]
            ans[index+n] = nums[index]

        return ans