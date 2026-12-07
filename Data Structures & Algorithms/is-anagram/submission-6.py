class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) !=len(t):
            return False
        
        n=len(s)
        dict={}
        for i in range (n):
            char =s[i]
            if char  not in dict :
                dict[char]=1
            else :
                dict[char]+=1    
        a=len(t)        
        for i in range(a):
            char=t[i]
            if char in dict:
                dict[char]-=1
                if dict[char]==0:
                  del dict[char]
        if  not dict:
            return True
        return False     

            


        
    
            