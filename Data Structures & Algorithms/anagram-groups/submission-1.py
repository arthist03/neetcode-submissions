class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map= defaultdict(list)
        results =[]

        for s in strs:
            sorted_s = tuple(sorted(s))
            anagram_map[sorted_s].append(s)

        for value in anagram_map.values():
            results.append(value)

        return results