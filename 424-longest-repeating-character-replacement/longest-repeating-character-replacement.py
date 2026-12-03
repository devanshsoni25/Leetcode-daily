class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        dict_s = dict()
        left = 0
        max_freq = 0
        max_result = 0

        for r in range(n):
            if s[r] in dict_s:
                dict_s[s[r]]+=1

            else:
                dict_s[s[r]] = 1

            max_freq = max(max_freq,dict_s[s[r]])
            window_size = r-left+1

            if window_size-max_freq>k:
                dict_s[s[left]]-=1
                left+=1

            max_result = max(max_result,r-left+1)

        return max_result

    