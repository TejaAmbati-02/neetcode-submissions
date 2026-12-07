## Valid Anagram
from collections import defaultdict, OrderedDict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic1 = defaultdict(int)
        dic2 = defaultdict(int)

        for value in s:
            if value not in dic1:
                dic1[value] =1
            else:
                dic1[value] +=1

        for value in t:
            if value not in dic2:
                dic2[value] =1
            else:
                dic2[value] +=1

        print(dic1)
        print(dic2)


        len1 = len(dic1)
        len2 = len(dic2)

        if len1 != len2:
            return False

        for value in dic1:
            print(value)
            if value not in dic2:
                return False
            if dic1[value] != dic2[value]:
                return False
        return True
