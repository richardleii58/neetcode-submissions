class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        hm1 = {}
        hm2 = {}
        if len(s1) > len(s2):
            return False
        
        windowSize = len(s1)
        slow = 0
        fast = windowSize - 1

        for element in s1:
            if element in hm1:
                hm1[element] +=1
            else:
                hm1[element] =1
        
        for i in range(slow, fast + 1):
            if s2[i] in hm2:
                hm2[s2[i]] += 1
            else:
                hm2[s2[i]] = 1
        
        if hm1 == hm2:
            return True
        
        while fast < len(s2) - 1:
            hm2[s2[slow]] -= 1

            if hm2[s2[slow]] == 0:
                hm2.pop(s2[slow])
            
            slow +=1
            fast +=1

            if s2[fast] in hm2:
                hm2[s2[fast]] += 1
            else:
                hm2[s2[fast]] = 1

            if hm1 == hm2:
                return True
        return False     


# Initialise hashmap1 and hashmap2

# If len(s1) > len(s2):
#     Return False

# Set windowSize = len(s1)
# Set slow = 0
# Set fast = windowSize - 1

# Build hashmap1 using character frequencies of s1
# Build hashmap2 using character frequencies of initial window in s2

# If hashmap1 == hashmap2:
#     Return True

# While fast < len(s2) - 1:

#     Decrement frequency of s2[slow] in hashmap2

#     If frequency of s2[slow] == 0:
#         Remove key from hashmap2

#     Move slow one position right
#     Move fast one position right

#     Increment frequency of s2[fast] in hashmap2
#     (Create key if it does not exist)

#     If hashmap1 == hashmap2:
#         Return True

# Return False