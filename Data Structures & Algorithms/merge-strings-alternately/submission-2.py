class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        output = ""
        # if len(word1) == 0:
        #     return word2
        # if len(word2) == 0:
        #     return word1

        limit = min(len(word1), len(word2))
        i = 0
        j = 0
        while i < limit:
            output += word1[i] + word2[i]
            i +=1
        if len(word1) == i:
            output += word2[i:]
        else:
            output += word1[i:]
        
        print(output)
        return output
            