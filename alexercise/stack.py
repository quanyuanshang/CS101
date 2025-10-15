from collections import deque

class MyQueue:

    def __init__(self):
        self.stackin = []
        self.stackout = []
        

    def push(self, x: int) -> None:
        self.stackin.append(x)
        

    def pop(self) -> int:
        if self.empty():
            return None

        if self.stackout:
            return self.stackout.pop()#这里的pop是列表的内置方法，后进先出
        else:
            for i in range(len(self.stackin)):
                self.stackout.append(self.stackin.pop())
            return self.stackout.pop()
        

    def peek(self) -> int:
        return self.stackout[-1] if self.stackout else self.stackin[0] if self.stackin else None
        

    def empty(self) -> bool:
        return self.stackin==[] and self.stackout==[]
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()



class MyStack:

    def __init__(self):
        self.queue = deque()

    def push(self, x: int) -> None:
        self.queue.append(x)

    def pop(self) -> int:
        if self.empty():
            return None
        for i in range(len(self.queue)-1):
            self.queue.append(self.queue.popleft())
        return self.queue.popleft()
        

    def top(self) -> int:
        if self.empty():
            return None
        for i in range(len(self.queue)-1):
            self.queue.append(self.queue.popleft())
        tmp= self.queue.popleft()
        self.queue.append(tmp)
        return tmp
        

    def empty(self) -> bool:
        return not self.queue
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()


class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for i in range(len(s)):
            if s[i]=='(':
                stack.append(')')
            elif s[i]=='{':
                stack.append('}')
            elif s[i]=='[':
                stack.append(']')
            elif not stack or stack[-1]!=s[i]:
                return False
            else:
                stack.pop()
        if not stack:
            return True
        else:
            return False
                
            
class MyQueue:
    def __init__(self):
        self.queue=deque()
    def pop(self,value):
        if self.queue and self.queue[0]==value:
            self.queue.popleft()
       
    def push(self,value):
        while self.queue and value>self.queue[-1]:
            self.queue.pop()#pop() 方法默认是弹出（移除并返回）最右边的元素 
        self.queue.append(value)
    
    def front(self):
        return self.queue[0]



class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        que=MyQueue()
        result=[]
        for i in range(k):
            que.push(nums[i])
        result.append(que.front())
        for i in range(k,len(nums)):
            que.pop(nums[i-k])
            que.push(nums[i])
            result.append(que.front())


        return result



import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        table={}
        for num in nums:
            table[num]=table.get(num,0)+1
        pri_que=[]

        for key,freq in table.items():
            heapq.heappush(pri_que,(freq,key))#sort by first element
            if len(pri_que)>k:
                heapq.heappop(pri_que)
        result=[0]*k
        for i in range(k-1,-1,-1):
            result[i]=heapq.heappop(pri_que)[1]#堆不是完全排序的数组，不能直接按索引访问。应该使用 heappop() 来获取有序结果。
        return result
    

#单调栈
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer=[0]*len(temperatures)
        stack=[0]
        for i in range(len(temperatures)):
          if temperatures[i]<=temperatures[stack[-1]]:
            stack.append(i)
          else:
            while stack and temperatures[i]>temperatures[stack[-1]]:
              answer[stack[-1]]=i-stack[-1]
              stack.pop()
            stack.append(i)
        return answer
    


class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        result=[-1]*len(nums1)
        stack=[0]
        table={}
        for i in range(len(nums1)):
            table[nums1[i]]=i
        for i in range(1,len(nums2)):
          if nums2[i]<=nums2[stack[-1]]:
            stack.append(i)
          else:
            while stack and nums2[i]>nums2[stack[-1]]:
                if nums2[stack[-1]] in nums1:
                    index=nums1.index(nums2[stack[-1]])
                    result[index]=nums2[i]
                stack.pop()
            stack.append(i)
        return result
          
        
          
class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        result=[-1]*len(nums)
        stack=[0]
        for i in range(1,2*len(nums)):
            if nums[i%len(nums)]<=nums[stack[-1]]:
                stack.append(i%len(nums))
            else:
                while stack and nums[i%len(nums)]>nums[stack[-1]]:
                    result[stack[-1]]=nums[i%len(nums)]
                    stack.pop()
                stack.append(i%len(nums))

        return result
    


    class Solution:
    def trap(self, height: List[int]) -> int:
        stack=[0]
        result=0
        for i in range(1,len(height)):
            if height[i]<=height[stack[-1]]:
                stack.append(i)
            else:
                while stack and height[i]>height[stack[-1]]:
                    
                    left=height[i]
                    right=height[stack[len(stack)-2]]
                    h=min(left,right)-height[stack[-1]]
                    w=i-stack[len(stack)-2]-1
                    result+=h*w
                    stack.pop()
                stack.append(i)
        return result