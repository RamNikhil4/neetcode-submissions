class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=0
        r=0
        ans=0
        hashSet=set()
        while r<len(s):
            while s[r] in hashSet:
                hashSet.remove(s[l])
                l+=1
            hashSet.add(s[r])
            ans=max(ans,r-l+1)
            r+=1
        return ans
