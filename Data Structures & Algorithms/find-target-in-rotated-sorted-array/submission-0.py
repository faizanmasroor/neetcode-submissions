class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if nums[0] < nums[-1]:
            return self.binarySearch(nums, target, 0, len(nums) - 1)
        l = 0
        r = len(nums) - 1
        while r - l > 1:
            mid = (l + r) // 2
            if nums[mid] > nums[l]:
                l = mid
            else:
                r = mid
        leftSearch = self.binarySearch(nums, target, 0, r - 1)
        rightSearch = self.binarySearch(nums, target, r, len(nums) - 1)
        if leftSearch != -1:
            return leftSearch
        return rightSearch
    def binarySearch(self, nums: List[int], target: int, l: int, r: int) -> int:
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
        return -1
