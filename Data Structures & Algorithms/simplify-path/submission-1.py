class Solution:
    def simplifyPath(self, path: str) -> str:
        stack_1 = []
        
        i = 0
        while i < len(path):
            if path[i] != "/":
                test = ""
                while i < len(path) and path[i] != "/":
                    test += path[i]
                    i += 1

                if test == ".":
                    continue
                if test == "..":
                    if len(stack_1) > 0:
                        stack_1.pop()
                else:
                    stack_1.append(test)
            else:
                i += 1
        
        output = ""
        for i in range(len(stack_1)):
            output += "/" + stack_1[i]
        
        if len(output) == 0:
            output += "/"
        
        return output