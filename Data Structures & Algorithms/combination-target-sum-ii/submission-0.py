class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        results = []
        path = []
        candidates.sort()

        def dfs(start: int, total: int) -> None:                        
            if total > target:
                return

            if total == target:
                results.append(path.copy())
                return

            for j in range(start, len(candidates)):
                if j > start and candidates[j] == candidates[j-1]:
                    continue
                path.append(candidates[j])
                dfs(j + 1, total + candidates[j])
                path.pop()
                
        dfs(0, 0)

        return results

        