class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rs=0
        re=len(matrix)-1
        row=[]
        l=0
        while rs<=re:
            mid=(rs+re)//2
            if matrix[mid][0]>target:
                re=mid-1
            elif matrix[mid][-1]<target:
                rs=mid+1
            else :
                row = matrix[mid]
                break
        if not row:
            return False
        r=len(row)-1
        while l<=r:
            midc=(r+l)//2
            if row[midc]<target:
                l=midc+1
            elif row[midc]>target:
                r=midc-1
            else :
                return True
        return False
