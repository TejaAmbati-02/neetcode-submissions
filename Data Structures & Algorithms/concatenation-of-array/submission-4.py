class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        complete_arr = []

        # for num in nums:
        #     complete_arr.append(num)

        # for num in nums:
        #     complete_arr.append(num)

        # return complete_arr
        # length = len(nums) 
        # for i in range(length):
        #     complete_arr.insert(i,nums[i])
        #     complete_arr.insert(length + i,nums[i])
        # return complete_arr

        for i in range(2):
            for num in nums:
                complete_arr.append(num)

        return complete_arr