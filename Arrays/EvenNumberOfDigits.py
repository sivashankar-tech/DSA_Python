# https://leetcode.com/problems/find-numbers-with-even-number-of-digits/description/
import math


#Leetcode 1295

def IsEven(num):
    if num<0:
        num=num*-1
    digitsCount = int(math.log10(num))+1
    return digitsCount%2==0


def findCount(nums:list[int])->int:

    count=0
    for num in nums:
        if IsEven(num):
            count+=1

    return count