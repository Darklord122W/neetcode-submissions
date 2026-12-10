class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        b=arr[0]
        for i in range(len(arr)):
            # b=arr[i]
            for j in range(i+1,len(arr)):
                if arr[j]>b and (j!=len(arr)-1):
                    b=arr[j]
            arr[i]=b
            if i==(len(arr)-1):
                arr[i]=-1
        return arr