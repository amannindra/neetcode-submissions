class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
        stack = []
        output = []
        j = 0
        for i in range(len(pushed)):
            stack.append(pushed[i])
            while len(stack) > 0 and stack[-1] == popped[j]:
                # output.append(popped[0])
                # popped.pop(0)
                j += 1
                stack.pop()
            # print(f"{i}: {stack}")
        return len(stack) == 0

                
