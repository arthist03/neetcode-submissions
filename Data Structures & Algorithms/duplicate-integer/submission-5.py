class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashnet = set()

        for i in nums:
            if i in hashnet:
                return True
            hashnet.add(i)
        
        return False