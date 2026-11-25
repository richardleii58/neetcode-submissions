class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) -1
        leftMax = 0
        rightMax = 0
        res = 0

        while left < right:
            if height[left] <= height[right]:
                leftMax = max(leftMax, height[left]) 
                res += leftMax - height[left]    
                left += 1      
            else:
                rightMax = max(rightMax, height[right])
                res += rightMax - height[right]
                right -= 1
        
        return res
       

                








# Initialise left pointer at the start of the array
# Initialise right pointer at the end of the array

# Initialise leftMax = 0
# Initialise rightMax = 0
# Initialise res = 0

# While left pointer is less than right pointer:

#     If left element is smaller than or equal to right element:

#         Update leftMax if current left element is taller

#         Calculate water trapped:
#             leftMax - current left element

#         Add trapped water to res

#         Move left pointer one step right

#     Otherwise:

#         Update rightMax if current right element is taller

#         Calculate water trapped:
#             rightMax - current right element

#         Add trapped water to res

#         Move right pointer one step left

# Return res