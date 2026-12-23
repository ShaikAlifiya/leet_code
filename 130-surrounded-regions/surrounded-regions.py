class Solution:
    def solve(self, board: list[list[str]]) -> None:
        m=len(board)
        n=len(board[0])
        def dfs(r,c):
            if r>=m or c>=n or r<0 or c<0:
                return
            if board[r][c]!='O':
                return
            board[r][c]='#'
            dfs(r,c+1)
            dfs(r,c-1)
            dfs(r-1,c)
            dfs(r+1,c)    
        for i in range(m):
            if board[i][0]=='O':
                dfs(i,0)
            if board[i][n-1]=='O':
                dfs(i,n-1)
        for j in range(n):
            if board[0][j]=='O':
                dfs(0,j)
            if board[m-1][j]=='O':
                dfs(m-1,j)

        for i in range(m):
            for j in range(n):
                if board[i][j]=='O':
                    board[i][j]='X'
                if board[i][j]=='#':
                    board[i][j]='O'
        return board                


        """
        Do not return anything, modify board in-place instead.
        """
        