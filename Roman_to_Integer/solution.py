class Solution:
    def romanToInt(self, s: str) -> int:
        total=0
        current_val=0
        sym_val={
            'I':1,
            'V':5,
            'X':10,
            'L':50,
            'C':100,
            'D':500,
            'M':1000
            }
        for i in range(len(s)):
            current_val=sym_val[s[i]]
            if i+1<len(s) and current_val<sym_val[s[i+1]]:
                total-=current_val
            else:
                total+=current_val
        
            
        return total
        