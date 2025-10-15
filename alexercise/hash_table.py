class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        record=[0]*26
        for char in s :
            record[ord(char)-ord('a')]+=1
        for char in t:
            record[ord(char)-ord('a')]-=1
        for i in record:
            if i!=0:
                return False
        return True
    

# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from typing import List

class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        table = {}
        for num in nums1:
            table[num] = table.get(num, 0) + 1#key不存在则返回0

        res = set()
        for num in nums2:
            if num in table:
                res.add(num)
                del table[num]
        return list(res)
    



class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        record=dict()
        for i,val in enumerate(nums):
            if target-val in record:
                return [record[target-val], i]
            record[val]=i
        return []


class Solution:
    def fourSumCount(self, nums1: List[int], nums2: List[int], nums3: List[int], nums4: List[int]) -> int:
        record=dict()
        count=0
        for i in nums1:
            for j in nums2:
                record[i+j]=record.get(i+j,0)+1
        for i in nums3:
            for j in nums4:
                count=count+record.get(-(i+j),0)
        return count

        
            



class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result=[]
        
        for i in range(len(nums)):
            if nums[0]>0:
                return result
            if i>0 and nums[i]==nums[i-1]:
                continue
            left=i+1
            right=len(nums)-1
            while right>left:

                if nums[i]+nums[left]+nums[right]>0:
                    right-=1
                elif nums[i]+nums[left]+nums[right]<0:
                    left+=1
                else :
                    result.append([nums[i],nums[left],nums[right]])
                    while right > left and nums[right] == nums[right - 1]:
                        right -= 1
                    while right > left and nums[left] == nums[left + 1]:
                        left += 1
                    right-=1
                    left+=1

        return result


class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        result=[]

        for j in range(len(nums)):
            if j>0 and nums[j]==nums[j-1]:
                continue
            for i in range(j+1,len(nums)):
                if i>j+1 and nums[i]==nums[i-1]:
                    continue
                left=i+1
                right=len(nums)-1
                while right>left:
                    sum=nums[i]+nums[j]+nums[left]+nums[right]

                    if sum>target:
                        right-=1
                    elif sum<target:
                        left+=1
                    else :
                        result.append([nums[j],nums[i],nums[left],nums[right]])
                        while right > left and nums[right] == nums[right - 1]:
                            right -= 1
                        while right > left and nums[left] == nums[left + 1]:
                            left += 1
                        right-=1
                        left+=1

        return result

                
            

            
        