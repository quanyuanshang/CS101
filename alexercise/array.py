from typing import List

class Solution:
    def search(self,nums:list[int],target:int) -> int:
        left,right = 0,len(nums)-1#定义target在左闭右闭的区间内
        while left<=right:
            middle = left+(right-left)//2#整除
            if nums[middle]>target:
                right=middle-1
            elif nums[middle]<target:
                left=middle+1
            else:
                return middle
        return -1

            
            
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        slow=0
        fast=0
        size=len(nums)
        while fast<size:
            if nums[fast]!=val:
                nums[slow]=nums[fast]
                slow+=1

            fast+=1
        return slow
        

class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_len=float('inf')
        l=len(nums)
        left=0
        right=0
        cur_sum=0

        while right<l:
            cur_sum+=nums[right]
            while cur_sum>=target:
                min_len=min(min_len,right-left+1)
                cur_sum-=nums[left]
                left+=1
            right+=1
        return min_len if min_len!=float('inf') else 0
    


class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        nums=[[0]*n for _ in range(n)]
        startx,starty=0,0
        loop,mid=n//2,n//2
        count=1
        for offset in range(1, loop+1):
            for i in range(starty,n-offset):
                nums[startx][i]=count
                count+=1
            for i in range(startx,n-offset):
                nums[i][n-offset]=count
                count+=1
            for i in range(n-offset,starty,-1):
                nums[n-offset][i]=count
                count+=1
            for i in range(n-offset,startx,-1):
                nums[i][starty]=count
                count+=1
            startx+=1
            starty+=1
        if n%2!=0:
            nums[mid][mid]=count
        return nums




