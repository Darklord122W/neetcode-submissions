class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                b=arr[i+1]
                if arr[j]>b and (j!=len(arr)-1):
                    b=arr[j]
            arr[i]=b
            if i==(len(arr)-1):
                arr[i]=-1
        return arr