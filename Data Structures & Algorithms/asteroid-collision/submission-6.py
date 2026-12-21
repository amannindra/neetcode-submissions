class Solution:
    def asteroidCollision(self, a: List[int]) -> List[int]:
        s = []
        # print(f"original: {s}")
        i = 0
        # iteration = 0
        while i < len(a):
            if len(s) == 0:
                # print("adsa")
                s.append(a[i])
            # elif abs(s[-1]) == abs(a[i]):
            #     s.pop()
            elif s[-1] > 0 and a[i] < 0:
                print()
                if abs(s[-1]) < abs(a[i]):
                    s.pop()
                    # s.append(a[i])
                    continue
                elif abs(s[-1]) == abs(a[i]):
                    s.pop()
                # else:
                #     s.append(a[i])
                
            else:
                s.append(a[i])
            # print(f"{i}: {s}")
            i += 1
                
        return s

                # print(f"2. {output[-1]} > 0 and {asteroids[i]} > 0, Before: {c}, After: {output}")
                # print(f"2. Before: {c}, After: {output}")

        # for i in range(1, len(asteroids)):
        #     if len(output) == 0:
        #         output.append(asteroids[i])

        #     elif output[-1] < 0 and asteroids[i] < 0:
        #         c = output.copy()
        #         output.append(asteroids[i])
        #         # print(f"1. {output[-1]} < 0 and {asteroids[i]} < 0, Before: {c}, After: {output}")
        #         # print(f"1. Before: {c}, After: {output}")
        #     elif output[-1] > 0 and asteroids[i] > 0:
        #         c = output.copy()
        #         output.append(asteroids[i])
        #         # print(f"2. {output[-1]} > 0 and {asteroids[i]} > 0, Before: {c}, After: {output}")
        #         # print(f"2. Before: {c}, After: {output}")
        #     else:
        #         if abs(output[-1]) == abs(asteroids[i]):
        #             # print(f"3. {abs(output[-1])} == {abs(asteroids[i])}")
        #             c = output.copy()
        #             output.pop()
        #             # print(f"3. Before: {c}, After: {output}")
        #         elif abs(output[-1]) > abs(asteroids[i]):
        #             # print(f"4. {abs(output[-1])} > {abs(asteroids[i])}")
        #             continue
        #         elif abs(output[-1]) < abs(asteroids[i]):
        #             # print(f"5. {abs(output[-1])} < {abs(asteroids[i])}")
        #             c = output.copy()
        #             output.pop()
        #             output.append(asteroids[i])
        #             # print(f"5. Before: {c}, After: {output}")
        # return output
            


                