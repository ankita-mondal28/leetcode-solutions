class Solution:
    def pathsWithMaxScore(self, board: list[str]) -> list[int]:
        MOD = 10**9 + 7
        n = len(board)
        
        # max_score[r][c] stores the max score from 'E' to (r, c); -1 means unreachable
        max_score = [[-1] * n for _ in range(n)]
        ways = [[0] * n for _ in range(n)]
        
        max_score[0][0] = 0
        ways[0][0] = 1
        
        for r in range(n):
            for c in range(n):
                if (r == 0 and c == 0) or board[r][c] == 'X':
                    continue
                
                best_prev = -1
                # Check top, left, and top-left neighbors
                for dr, dc in ((-1, 0), (0, -1), (-1, -1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and max_score[nr][nc] != -1:
                        best_prev = max(best_prev, max_score[nr][nc])
                
                if best_prev == -1:
                    continue
                
                total_ways = 0
                for dr, dc in ((-1, 0), (0, -1), (-1, -1)):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and max_score[nr][nc] == best_prev:
                        total_ways = (total_ways + ways[nr][nc]) % MOD
                
                val = 0 if board[r][c] == 'S' else int(board[r][c])
                max_score[r][c] = best_prev + val
                ways[r][c] = total_ways
                
        if max_score[n - 1][n - 1] == -1:
            return [0, 0]
            
        return [max_score[n - 1][n - 1], ways[n - 1][n - 1]]