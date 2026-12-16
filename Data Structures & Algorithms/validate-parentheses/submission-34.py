class Solution:
    def isValid(self, s: str) -> bool:
        

        valid = { "}" : "{", 
                    "]" : "[",
                    ")" : "("    
                            }

        stack  = [] # ([{

        for i in s:

            if i in valid: # }
                if stack and valid[i] == stack[-1]:
                    stack.pop()
                else:
                    return False

            else:
                stack.append(i)

        if not stack:
            return True 
            
        else:
            return False