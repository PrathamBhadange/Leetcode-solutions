class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        result = []

        def solve(index, current):
            if index == n:
                result.append(current[:])
                return

            current.append(nums[index])
            solve(index + 1, current)
            current.pop()

            while index + 1 < n and nums[index] == nums[index + 1]:
                index += 1
            solve(index + 1, current)

        solve(0, [])

        return result
        