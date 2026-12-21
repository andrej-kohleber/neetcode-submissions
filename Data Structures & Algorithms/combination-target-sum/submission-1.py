class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        path = []

        def dfs(start: int, total: int) -> None:                        
            if total > target:
                return
                
            if total == target:
                result.append(path.copy())
                return


            for j in range(start, len(nums)):
                path.append(nums[j])
                dfs(j, total + nums[j])
                path.pop()

        dfs(0, 0)

        return result