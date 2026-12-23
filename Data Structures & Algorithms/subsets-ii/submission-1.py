class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()        
        result = []
        path = []

        def dfs(start: int) -> None:
            # if start == len(nums):                
            #     result.append(path.copy())
            #     return            
            result.append(path.copy())
            
            for j in range(start, len(nums)):
                if j > start and nums[j] == nums[j - 1]:
                    continue

                path.append(nums[j])
                dfs(j + 1)
                path.pop()
           

        dfs(0)

        return result