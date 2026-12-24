class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals, key=lambda item:item[0])
        print(f"sorted: {intervals}")
        before = intervals[0][1]
        fails = 0
        for i in range(1, len(intervals)):
            if intervals[i][0] >= before:
                before = intervals[i][1]
            else:
                fails +=1
                before = min(intervals[i][1], before)
        return fails
                
        #         if intervals[i][1] < before[1]:
        #             del intervals[]
        #             fails += 1
        #     else: 
        #         before = intervals[i]
        # return fails
        # #maxs = 0 # 2/
        # fails = 0

        # if len(intervals) < 1:
        #     return 0
        # intervals = sorted(intervals, key=lambda item: item[0])
        # print(intervals)
        
        # last = intervals[-1]
        # start = last[1]
        # for i in range(len(intervals)-2, -1, -1):
        #     interval = intervals[i]
        #     if last[0] >= interval[1]:
        #         last = interval
        #         if interval[0] >= start:
        #             fails += 1
        #         continue
        #     if start <= interval[0]:
        #         continuea
        #     last = interval
        #     fails += 1
        #     start = interval[0]

                
        return 1

            

