from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_map = defaultdict(int)
        t_map = defaultdict(int)
        if len(s) != len(t):
            return False
        else:
            for index in range(0, len(s)):
                s_map[s[index]] = s_map.get(s[index], 0) + 1
                t_map[t[index]] = t_map.get(t[index], 0) + 1
        return s_map == t_map