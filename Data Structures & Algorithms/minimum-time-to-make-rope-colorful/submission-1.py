class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
        dict1 = {} # {"a": 2, "b": 1}

        # for i in range(len(colors)): 
        #     if colors[i] in dict1:
        #         if dicts[colors[i]] > neededTime[i]:
        #             dicts[colors[i]] = neededTime[i]
        # total = 0 #1 
        # current = colors[0]# a a b
        # maximum = neededTime[0] #4 1 2
        i = 0
        total = 0
        while i < len(colors):
            j = i
            maximum = 0
            current = colors[i]
            while j < len(colors) and colors[j] == current:
                if neededTime[j] > maximum:
                    maximum = neededTime[j]
                total += neededTime[j]
                j += 1
            total -= maximum
            i = j 
        return total
            

            


        # for i in range(1, len(colors)):
        #     if colors[i] != current:
        #         current = colors[i]
        #         total += mins
        #         mins = neededTime[i]
        #     else:
        #         if mins > neededTime[i]:
        #             mins = neededTime[i]
        # return total



