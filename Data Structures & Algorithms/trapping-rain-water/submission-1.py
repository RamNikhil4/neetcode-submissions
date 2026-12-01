class Solution:
    def trap(self, height: List[int]) -> int:
        ans=0
        prefix=[0]*len(height)
        suffix=[0]*len(height)
        for i in range (1,len(height)):
            prefix[i]=max(prefix[i-1],height[i-1])
        for i in range(len(height)-2,-1,-1):
            suffix[i]=max(suffix[i+1],height[i+1])
        for i in range(len(height)):
            h=min(prefix[i],suffix[i])-height[i]
            if h<0:
                ans+=0
            else :
                ans+=h
        return ans  