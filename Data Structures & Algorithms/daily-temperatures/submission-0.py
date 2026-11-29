class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        tmp = []

        for i in range(len(temperatures) - 1, -1, -1):

            # While stack contains invalid temperatures:
                # Pop from stack
            
            while len(tmp) != 0 and temperatures[tmp[-1]] <= temperatures[i]:
                tmp.pop()

            if tmp:
                res[i] = tmp[-1] - i

            tmp.append(i)

        return res



# Initialise res with zeros, of length len(temperatures).
# Initialise an empty stack that stores indices.
# Iterate through temperatures from right to left.
# Remove elements from the stack that cannot be the next warmer temperature.
# If the stack still contains an element, calculate the difference between its top index and your current index.
# Push the current index onto the stack.
