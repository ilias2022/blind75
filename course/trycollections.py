import collections
from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        grp = defaultdict(list)
        for s in strs:
            k = "".join(sorted(s))
            grp[k].append(s)
        
        return list(grp.values())

    def groupAnagrams2(self, strs: list[str]) -> list[list[str]]:
        grp = {}
        for s in strs:
            k = "".join(sorted(s))
            anagrams = grp.get(k,[])
            anagrams.append(s)
            grp[k] = anagrams
        
        return list(grp.values())

print(Solution().groupAnagrams(["eat","tea","tan","ate","nat","bat"]))


q = collections.deque()