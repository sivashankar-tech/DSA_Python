class BinarySearch:

    def binary_search(self,arr:list[int],target:int)->int:

        start=0
        end=len(arr)-1
        while(start<=end):
            middle=(start+end)//2
            if(target<arr[middle]):
                end=middle-1
            elif target>arr[middle]:
                start=middle+1
            else:
                return middle


        return -1

if __name__=="__main__":
    arr=[-12,-10,-9,-6,1,5,7,9,23,45,66,77]
    target=9
    answer = BinarySearch().binary_search(arr,target)
    print(answer)
    target = -2
    answer = BinarySearch().binary_search(arr, target)
    print(answer)