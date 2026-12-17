class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic1 = dict()
        dic2 = dict()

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


        for value in dic1:
            if value not in dic2 or dic1[value] != dic2[value]:
                return False
        return True
        