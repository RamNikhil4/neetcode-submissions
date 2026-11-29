class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i=0
        j=len(numbers)-1
        while i<j:
            if target > numbers[i]+numbers[j]:
                i+=1
                continue
            if target < numbers[i]+numbers[j]:
                j-=1
                continue
            else :
                return [i+1,j+1]
        return [-1,-1]
            
            

        