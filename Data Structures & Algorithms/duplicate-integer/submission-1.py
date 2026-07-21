class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = {}

        for i in range(len(nums)):
            if nums[i] not in count:
                count[nums[i]] = 0
            count[nums[i]] += 1

        for i in range(len(nums)):
            if count[nums[i]] > 1:
                return True

        return False