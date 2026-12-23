class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = []
        groups = dict()
        for it in strs:
            anagram = dict()
            for i in it:
                if i in anagram:
                    anagram[i] += 1
                else:
                    anagram[i] = 1
            anagrams.append(anagram)
        for (j, a) in enumerate(anagrams):
            key = tuple(sorted(a.items()))
            if key in groups:
                groups[key].append(j)
                continue
            groups[key] = [j]
        out = []
        for it in groups.keys():
            temp = []
            for idx in groups[it]:
                temp.append(strs[int(idx)])
            out.append(temp)
        return out