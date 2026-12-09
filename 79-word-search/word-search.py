class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        seen = set()

        def dfs(r: int, c: int, idx: int) -> bool:
            # Matched every character in `word`
            if idx == len(word):
                return True

            # Out of bounds, already visited on current path, or wrong character
            if (
                r < 0 or r >= rows or
                c < 0 or c >= cols or
                (r, c) in seen or
                board[r][c] != word[idx]
            ):
                return False

            seen.add((r, c))

            # Explore all 4 directions for the next character
            found = (
                dfs(r - 1, c, idx + 1) or
                dfs(r + 1, c, idx + 1) or
                dfs(r, c - 1, idx + 1) or
                dfs(r, c + 1, idx + 1)
            )

            # Backtrack: unmark cell before returning
            seen.remove((r, c))
            return found

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0] and dfs(r, c, 0):
                    return True

        return False