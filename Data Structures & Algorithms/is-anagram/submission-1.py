class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_let = dict()
        t_let = dict()
        for i in s:
            if i in s_let:
                s_let[i] += 1
            else:
                s_let[i] = 1
        for j in t:
            if j in t_let:
                t_let[j] += 1
            else:
                t_let[j] = 1
        return s_let == t_let