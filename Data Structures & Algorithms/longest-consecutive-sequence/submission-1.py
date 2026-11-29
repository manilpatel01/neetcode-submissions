class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        numSet = set(nums)
        longest = 1

        for i in nums:
            if (i-1) not in numSet:
                curr_length = 1
                while (i+1) in numSet:
                    curr_length+=1
                    i=i+1
                longest = max(longest, curr_length)

        return longest

