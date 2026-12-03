class Solution:
    def isValid(self, s: str) -> bool:
        complements = {'(':')', '{':'}','[':']'}
        first_list = []
        for i in range(len(s)):
            if s[i] in complements:
                first_list.append(s[i])
            else:
                if (len(first_list) != 0) and (s[i] == complements[first_list[-1]]):
                    first_list.pop()
                else:
                    return False
        
        if len(first_list) == 0:
            return True
        
        return False