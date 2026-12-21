class Solution:
    def addSpaces(self, s: str, spaces) -> str:
        output = ""
        j = 0
        for i in range(len(s)):
            if j < len(spaces) and i == spaces[j]:
                output += " " + s[i]
                j += 1
            else:
                output += s[i]
        return output
