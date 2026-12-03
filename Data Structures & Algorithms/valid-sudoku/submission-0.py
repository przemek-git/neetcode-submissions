class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = defaultdict(set)

        for col in range(len(board)):
            for row in range(len(board[col])):
                item = board[col][row]
                if item == ".":
                    continue
                else:
                    item = int(item)
                    boxN = str(col//3) + str(row//3)
                    
                    if item in rows[row]:
                        return False
                    else:
                        rows[row].add(item)
                    
                    if item in cols[col]:
                        return False
                    else:
                        cols[col].add(item)

                    if item in boxes[boxN]:
                        return False
                    else:
                        boxes[boxN].add(item)


        return True