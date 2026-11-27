class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dict_s = dict()
        ans = 0
        left = 0

        for i in range(len(s)):
            if s[i] not in dict_s:
                dict_s[s[i]] = 1

            else:
                dict_s[s[i]]+=1

            while dict_s[s[i]]>1:
                dict_s[s[left]]-=1
                left+=1

            ans = max(ans,i-left+1)

        return ans
