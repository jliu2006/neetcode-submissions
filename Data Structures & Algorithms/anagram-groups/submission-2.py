class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            # two words are anagrams if their sorted versions are identical
            key = ''.join(sorted(word)) 
            if key in groups:
                groups[key].append(word)
            else:
                groups[key] = [word]
            # direct use of word avoids indexing
        return list(groups.values())
        # allows us to print the dict's contents