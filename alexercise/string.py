class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        left=0
        right=len(s)-1
        while left < right:
            tmp=s[left]
            s[left]=s[right]
            s[right]=tmp
            left+=1
            right-=1
        return s
    


class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        p = 0
        while p < len(s):
            p2 = p+k
            s=s[:p]+s[p:p2][::-1]+s[p2:]
            p+=2*k
        return s
    


class Solution:
    def reverseWords(self, s: str) -> str:
        s=s[::-1]
        s=" ".join( word[::-1] for word in s.split())
        return s
    

class Solution:
    def getNext(self,next:List[int],s:str)->None:
        j=0
        next[0]=0
        for i in range(1,len(s)):
            while j>0 and s[i]!=s[j]:
                j=next[j-1]
            if s[i]==s[j]:
                j+=1
            next[i]=j
    def strStr(self, haystack: str, needle: str) -> int:
        if len(needle) == 0:
            return 0
        next=[0]*len(needle)
        
        j=0
        self.getNext(next,needle)
        for i in range(len(haystack)):
            while j>0 and haystack[i]!=needle[j]:
                j=next[j-1]
                print("]")
            if(haystack[i]==needle[j]):
                j+=1
                
            if j==len(needle):
                return i-len(needle)+1 
        return -1
    

    class Solution:
        def getNext(self,next:List[int],s:str)->None:
            j=0
            next[0]=0
            for i in range(1,len(s)):
                while j>0 and s[i]!=s[j]:
                    j=next[j-1]
                if s[i]==s[j]:
                    j+=1
                next[i]=j
        def repeatedSubstringPattern(self, s: str) -> bool:
            
            next=[0]*len(s)
            self.getNext(next,s)
            if len(s)%(len(s)-next[-1])==0 and next[-1]!=0:
                return True
            return False

        
        

        