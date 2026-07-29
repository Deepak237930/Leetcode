class Solution(object):
    def reverse(self, x):
        num=0
        ans=0
        if x<0:
            x=-x
            sign=-1
        else :
            sign= +1
            
        while x>0:
            num=x%10
            x=x//10
            ans=num+ans*10
        if -2**31 <= ans <= 2**31 - 1:
            return sign*ans
        else :
            return 0
        
        
