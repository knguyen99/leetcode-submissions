class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9

        for r in range(9):
            for c in range(9):
                if board[r][c] != ".":
                    mask = 1 << (int(board[r][c]) - 1)
                    box_num = (r // 3) * 3 + (c // 3)
                    if rows[r] & mask != 0 or cols[c] & mask != 0 or boxes[box_num] & mask != 0:
                        return False
                    rows[r] |= mask
                    cols[c] |= mask
                    boxes[box_num] |= mask
        return True