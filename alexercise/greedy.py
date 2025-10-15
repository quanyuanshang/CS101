class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        index=len(s)-1
        result=0
        g.sort()
        s.sort()
        for i in range(len(g)-1,-1,-1):
            if index >= 0 and s[index]>=g[i]:
                result+=1
                index-=1
        return result
class Solution:
    def wiggleMaxLength(self, nums: List[int]) -> int:
        if len(nums)<=1:
            return 1
        result=1
        prediff=0
        curdiff=0
        for i in range(len(nums)-1):
            curdiff=nums[i+1]-nums[i]
            
            if ( curdiff>0 and prediff<=0 ) or ( curdiff<0 and prediff>=0 ):
                result+=1
                prediff=curdiff
        return result



        class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        count=0
        result=-100000
        for i in range(len(nums)):
            count+=nums[i]
            result=max(result,count)
            if count<0:
                count=0
            
        return result


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices)<2:
            return 0
        sum=0
        result=0
        for i in range(1,len(prices)):
            delta=prices[i]-prices[i-1]
            if delta>0:
                sum+=delta
                result=max(sum,result)
        return result



class Solution:
    def jump(self, nums: List[int]) -> int:
        if len(nums)==1:
            return 0
        nextcover=0
        curcover=0
        step=0
    
        for i in range(len(nums)-1):
            nextcover=max(nextcover,i+nums[i])
            if i==curcover:
                curcover=nextcover
                step+=1
                

        
        return step


        

