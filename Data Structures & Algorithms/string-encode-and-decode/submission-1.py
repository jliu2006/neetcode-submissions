class Solution:

    def encode(self, strs: List[str]) -> str:
        out = ""
        for it in strs:
            out += f"{len(it)}#{it}"
        return out

    def decode(self, s: str) -> List[str]:
        out = []
        reads = ""
        i = 0
        while i < len(s):
            if s[i] == "#":
                length = int(reads)
                out.append(s[ i+1 : i+length+1])
                i += length+1
                reads = ""
            else: 
                reads += s[i]
                i += 1
        return out