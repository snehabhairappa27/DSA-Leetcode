class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = []
        n = len(nums)
        nums.sort()
        for k in range(n-2):
            if(k > 0 and nums[k] == nums[k-1]):
                continue
            left = k+1
            right = n - 1

            while left < right:
                total = nums[k] + nums[left] + nums[right]

                if total == 0:
                    res.append([nums[k],nums[left],nums[right]])
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left-1]:
                        left += 1

                    while left < right and nums[right] == nums[right+1]:
                        right -= 1

                elif total < 0:
                    left += 1
                else:
                    right -= 1
        return res

                
        