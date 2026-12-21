class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []
        result = []

        def dfs(start, total) -> None:
            if total == target:
                results.append(result.copy())
                return
            if total > target:
                return

            for j in range(start, len(nums)):
                result.append(nums[j])
                dfs(j, total + nums[j])
                result.pop()

            return

        dfs(0, 0)

        return results




