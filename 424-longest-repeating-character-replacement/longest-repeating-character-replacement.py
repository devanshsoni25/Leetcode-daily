class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        dict_s = dict()
        len_s = len(s)
        max_freq = 0
        max_result = 0

        for r in range(len(s)):
            if s[r] in dict_s:
                dict_s[s[r]]+=1

            else:
                dict_s[s[r]] = 1

            max_freq = max(max_freq , dict_s[s[r]])

            if r-l+1-max_freq>k:
                dict_s[s[l]]-=1
                l+=1

            max_result = max(max_result, r-l+1)

        return max_result
