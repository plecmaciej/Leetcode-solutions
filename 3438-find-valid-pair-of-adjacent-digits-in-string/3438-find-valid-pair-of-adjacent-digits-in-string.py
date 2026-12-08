from collections import OrderedDict

class Solution:
    def findValidPair(self, s: str) -> str:
        count = Counter(s)
        output = ""
        i = 0
        
        while i < len(s) - 1:
            first = s[i]
            second = s[i+1]
            
            if first != second:
                if count[first] == int(first):
                    if count[second] == int(second):
                        return first+second
                    else:
                        i+=1
            i+=1
                
        return ""
        