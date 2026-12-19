class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        L=set()
        for i in nums:
            if i in L:
                return True
            else:
                L.add(i)
        return False

