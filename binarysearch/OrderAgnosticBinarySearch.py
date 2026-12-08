class OrderAgnosticBS:

    def order_agnostic_bs(self,arr:list[int],target:int)->int:
        start=0
        end=len(arr)-1

#find whether the array is in ascending or descending order
        isAsc:bool = arr[start]<arr[end]


        while start<=end:
            middle = (start + end) // 2
            if target==arr[middle]:
                return middle

            if isAsc:
                if target<arr[middle]:
                    end = middle-1
                else:
                  start=middle+1
            else:
                if target<arr[middle]:
                    start = middle+1
                else:
                    end=middle-1

if __name__ == '__main__':
    arr=[90,80,45,33,22,10,9,8,6,5]
    target=10
    answer=OrderAgnosticBS().order_agnostic_bs(arr,target)
    print(answer)