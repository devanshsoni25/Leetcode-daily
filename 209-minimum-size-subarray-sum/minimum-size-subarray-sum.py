class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n = len(nums)
        l = 0
        current_sum = 0
        min_len = float('inf')

        for right in range(n):
            current_sum += nums[right]
            while l<n and current_sum >= target:
                if current_sum >= target:
                    min_len = min(right-l+1,min_len)
                    current_sum-=nums[l]
                    l+=1

        if min_len == float('inf'):
            return 0


        return min_len

