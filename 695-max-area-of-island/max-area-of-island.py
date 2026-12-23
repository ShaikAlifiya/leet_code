class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        def dfs(r,c):
            if r<0 or c<0 or r>=m or c>=n:
                return 0
            if grid[r][c]!=1:
                return 0
            grid[r][c]=0
            area=1
            area=area+dfs(r,c+1)
            area=area+dfs(r,c-1)
            area=area+dfs(r+1,c)
            area=area+dfs(r-1,c)
            return area
        mx=0    
        for r in range(m):
            for c in range(n):
                if grid[r][c]==1:
                    area=dfs(r,c)
                    mx=max(mx,area)
        return mx                        

        