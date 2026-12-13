class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        num_set = set(nums)
        best = 0

        for num in num_set:
            curr_run = 0
            if num-1 not in num_set:
                while num+curr_run in num_set:
                    curr_run += 1

            if curr_run > best:
                best = curr_run

        return best

        