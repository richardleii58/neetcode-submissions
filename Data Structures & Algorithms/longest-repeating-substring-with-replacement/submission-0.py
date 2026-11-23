class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
    # Initialize slow = 0
    # Initialize maxLength = 0
    # Initialize hashmap = {}

    # For fast in range(len(string)):

    #     1. Add string[fast] into hashmap
    #     (increase its frequency by 1)

    #     2. Calculate:
    #     windowSize = fast - slow + 1
    #     maxFreq = highest character frequency in hashmap
    #     replacements = windowSize - maxFreq

    #     3. If replacements > k:
    #         Decrease frequency of string[slow]
    #         Move slow pointer right by 1
    #         (Repeat until window is valid)

    #     4. Update:
    #     maxLength = max(maxLength, fast - slow + 1)

    # Return maxLength

        slow = 0
        maxLength = 0
        hashmap = {}

        for fast in range(len(s)):
            if s[fast] in hashmap:
                hashmap[s[fast]] += 1
            else:
                hashmap[s[fast]] = 1

            windowSize = fast - slow + 1
            maxFreq = max(hashmap.values())
            replacements = windowSize - maxFreq

            while replacements > k:
                hashmap[s[slow]] -= 1
                slow += 1

                windowSize = fast - slow + 1
                maxFreq = max(hashmap.values())
                replacements = windowSize - maxFreq

            maxLength = max(maxLength, fast - slow + 1)

        return maxLength
        