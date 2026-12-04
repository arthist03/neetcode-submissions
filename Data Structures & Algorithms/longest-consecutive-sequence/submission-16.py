class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest = 0
        
        for n in nums:
            if (n - 1) not in nums:
                current_n = n
                current_s = 1
                
                while (current_n + 1) in nums:
                    current_n += 1
                    current_s += 1
                
                longest = max(longest, current_s)
        return longest