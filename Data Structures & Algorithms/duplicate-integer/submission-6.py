from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dic = dict()#defaultdict(int)
        for value in nums:
            if value not in dic:
                dic[value] = 1
            else:
                dic[value] +=1

        for value in dic:
            if dic[value] > 1:
                return True
        return False


        