class Solution:
    def resultingString(self,s:str)->str:
        str1="abcdefghijklmnopqrstuvwxyza"
        str2="azyxwvutsrqponmlkjihgfedcba"
        i=0
        while i<len(s)-1:
            if (s[i]+s[i+1] in str1) or (s[i]+s[i+1] in str2):
                s=s[:i]+s[i+2:]
                i=max(0,i-1)
            else:
                i+=1
        return s