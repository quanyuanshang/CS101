        
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp=[0]*(len(cost)+1)
        dp[0]=0
        dp[1]=0
        if len(cost)==2:
            return min(cost[0],cost[1])
        for i in range(2,len(cost)+1):
            dp[i]=min(dp[i-1]+cost[i-1],dp[i-2]+cost[i-2])
        return dp[-1]



class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp=[[0]*n for _ in range(m)]#第一个索引是行，第二个索引是列
        for i in range(n):
            dp[0][i]=1
        for i in range(m):
            dp[i][0]=1
        for i in range(1,m):
            for j in range(1,n):
                dp[i][j]=dp[i-1][j]+dp[i][j-1]
        return dp[m-1][n-1]
    



    class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m=len(obstacleGrid)
        n=len(obstacleGrid[0])
        if obstacleGrid[m - 1][n - 1] == 1 or obstacleGrid[0][0] == 1:
            return 0
        dp=[[0]*n for _ in range(m)]
        for i in range(n):
            if obstacleGrid[0][i]==0:
                dp[0][i]=1
            elif obstacleGrid[0][i]==1:
                break

        for i in range(m):
            if obstacleGrid[i][0]==0:
                dp[i][0]=1
            elif obstacleGrid[i][0]==1:
                break
        for i in range(1,m):
            for j in range(1,n):
                if obstacleGrid[i][j]==0:
                    dp[i][j]=dp[i-1][j]+dp[i][j-1]
                elif obstacleGrid[i][j]==1:
                    dp[i][j]=0
        return dp[m-1][n-1]
    



    class Solution:
    def integerBreak(self, n: int) -> int:
        dp=[0]*(n+1)
        dp[2]=1
        for i in range(3,n+1):
            for j in range(1,i):
                dp[i]=max(dp[i],j*(i-j),j*dp[i-j])
                print(f"dp[{i}]:{dp[i]}")
        return dp[n]


        
def backpack2():
    n,backweight=map(int,input().split())
    weight=list(map(int,input().split()))
    value = list(map(int, input().split()))

    dp=[[0]*(backweight+1) for _ in range(n)]
    for j in range(weight[0],backweight):
        dp[0][j]=value[0]
    for i in range(1,n):
        for j in range(weight[0],backweight):
            if j<weight[i]:
                dp[i][j]=dp[i-1][j]
            else:
                dp[i][j]=max(dp[i-1][j],dp[i-1][j-weight[i]]+value[i])
    print(dp[n-1][backweight])
        
def backpack1():
    n,backweight=map(int,input().split())
    weight=list(map(int,input().split()))
    value = list(map(int, input().split()))

    dp=[0]*(backweight+1)
    for j in range(weight[0],backweight):
        dp[j]=value[0]
    for i in range(1,n):
        for j in range(backweight,weight[i]-1,-1):
            dp[j]=max(dp[j],dp[j-weight[i]]+value[i])
    print(dp[backweight])
        





class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        sum1=0
        for i in range(len(nums)):
            sum1+=nums[i]
        if sum1%2!=0:
            return False
        sum1=sum1//2
        dp=[0]*(sum1+1)
        for num in nums:  
            for j in range(sum1,num-1,-1):
                dp[j]=max(dp[j],dp[j-num]+num)
                #print(f"dp[{j}]:{dp[j]}")
        if dp[sum1]==sum1:
            return True
        else: 
            return False



        


class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp=[0]*(amount+1)
        dp[0]=1
        for i in range(len(coins)):
            for j in range(amount+1):
                if coins[i]<=amount and j>=coins[i]:
                    dp[j]+=dp[j-coins[i]]
                    # print(dp[j])
        return dp[amount]
