class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        L = [1] * n

        prefix = 1
        for i in range(n):
            L[i] = prefix
            prefix = prefix * nums[i]

        suffix = 1
        for i in range(n - 1, -1, -1):
            L[i] = L[i] * suffix
            suffix = suffix * nums[i]

        return L