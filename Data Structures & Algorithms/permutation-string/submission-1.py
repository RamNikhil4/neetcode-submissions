class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        map1={}
        map2={}
        for i in s1:
            map1[i]=1+map1.get(i,0)
        for i in range(len(s1)):
            map2[s2[i]]=1+map2.get(s2[i],0)

            print(map2)
        if map1==map2:
            return True
        for j in range(len(s1),len(s2)):

            map2[s2[j-len(s1)]]-=1
            if map2[s2[j-len(s1)]]==0:
                del map2[s2[j-len(s1)]]
            map2[s2[j]]=1+map2.get(s2[j],0)

            if map1==map2:
                return True
        return False
        

        
        


        