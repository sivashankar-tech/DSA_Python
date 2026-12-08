def linearSearch(arr:list,target:int,start:int,end:int)->int:

    if len(arr)==0:
     return -1

    for i in range(start,end):
        if arr[i]==target:
            return i
    return -1
def find_min_element(arr:list)->int:

    if len(arr)==0:
        return -1

    min = arr[0]
    for i in range(1,len(arr)):
        if arr[i]<min:
            min=arr[i]

    return min



if __name__=='__main__':
    arr=[1,2,3,4,5,6,7,8,9,10]
    print(linearSearch(arr,6,1,7))
    arr2=[8,4,5,-2,-5,66,55,987]
    print(find_min_element(arr2))



