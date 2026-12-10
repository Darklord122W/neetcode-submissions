class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for i in range(len(arr)):
            b=arr[i]
            for j in range(i+1,len(arr)):
                if (j!=len(arr)-1):
                    b=arr[j]
            arr[i]=b
            if i==(len(arr)-1):
                arr[i]=-1
        return arr