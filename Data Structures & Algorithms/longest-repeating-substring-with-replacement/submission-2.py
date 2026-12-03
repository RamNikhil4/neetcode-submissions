class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hashMap={}
        l=0
        r=0
        res=0
        maxf=0
        
        while r<len(s):
            hashMap[s[r]]=1+hashMap.get(s[r],0)
            maxf=max(hashMap[s[r]],maxf)
            while(r-l+1-maxf>k):
                hashMap[s[l]]-=1
                l+=1
            res=max(r-l+1,res)
            r+=1
        return res

            
