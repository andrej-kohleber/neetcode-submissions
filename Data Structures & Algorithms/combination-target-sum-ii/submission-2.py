class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        results = []
        result = []

        candidates.sort()

        def dfs(start: int, total: int) -> None:
            if total == target:
                results.append(result.copy())
                return
            if total > target:
                return
            
            for j in range(start, len(candidates)):
                if j > start and candidates[j] == candidates[j - 1]:
                    continue
                result.append(candidates[j])
                dfs(j + 1, total + candidates[j])
                result.pop()

            return

        dfs(0, 0)

        return results
        