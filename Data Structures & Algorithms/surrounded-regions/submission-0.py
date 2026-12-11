class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS,COLS=len(board),len(board[0])
        directions=[[0,1],[0,-1],[1,0],[-1,0]]
        q=deque()
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'O':
                    if (r == 0 or r == ROWS - 1 or c == 0 or c == COLS - 1):
                        q.append((r, c))
                        board[r][c] = 'S'
        while q:
            r,c=q.popleft()
            for dx,dy in directions:
                nr,nc=r+dx,c+dy
                if (0 <= nr < ROWS and
                    0 <= nc < COLS and
                    board[nr][nc] == 'O'):
                    board[nr][nc]="S"
                    q.append((nr,nc))
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c]=="O":
                    board[r][c]="X"
                elif board[r][c] == 'S':
                    board[r][c] = 'O'
        