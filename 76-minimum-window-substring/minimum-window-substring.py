class Solution:
    def minWindow(self, s: str, t: str) -> str:
        sdict = dict()
        tdict = dict()

        for char in t:
            if char in tdict:
                tdict[char]+=1

            else:
                tdict[char]=1

            
        mi = float('inf')
        cnt = 0
        k = -1
        l = 0

        for i in range(len(s)):
            if s[i] in sdict:
                sdict[s[i]]+=1

            else:
                sdict[s[i]]=1

            
            if s[i] in tdict and sdict[s[i]]<=tdict[s[i]]:
                cnt+=1

            while cnt == len(t):
                max_len = i-l+1

                if max_len < mi:
                    mi = max_len

                    k = l

                if s[l] in tdict and sdict[s[l]]<=tdict[s[l]]:
                    cnt -= 1

                sdict[s[l]]-=1
                l+=1

        if k == -1:
            return ""

        return s[k:k+mi]