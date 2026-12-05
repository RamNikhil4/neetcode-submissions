class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t=="":
            return ""
        tCount={}
        sCount={}
        resLen=float("infinity")
        res=[-1,-1]
        for c in t :
            tCount[c]=1+tCount.get(c,0)
        l=0
        have=0
        need= len(tCount)
        for r in range(len(s)):
            c=s[r]
            sCount[c]=1+sCount.get(c,0)
            if c in tCount and tCount[c]==sCount[c]:
                have+=1
            while have==need:
                if r-l+1 < resLen:
                    res=[l,r]
                    resLen=r-l+1
                sCount[s[l]]-=1
                if s[l] in tCount and sCount[s[l]]<tCount[s[l]]:
                    have-=1
         
                l+=1
        start,end=res
        if resLen!=float("infinity"):
            return s[start:end+1]
        else :
            return ""

        



        