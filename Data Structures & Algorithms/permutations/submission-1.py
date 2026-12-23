class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        results = []
        result = []     
        used = [False] * len(nums)

        def dfs() -> None:
            if len(result) == len(nums):
                results.append(result.copy())
                return

            for i in range(len(nums)):    
                if used[i]:
                    continue
                used[i] = True
                result.append(nums[i])
                dfs()
                used[i] = False
                result.pop()

        dfs()

        return results
        