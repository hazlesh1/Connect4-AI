ROWS = [4, 5, 6, 7, 8]

# check valid row count
def check_rows(v):
    try:
        n = int(v)
        if n in ROWS:
            return n
    except (TypeError, ValueError):
        pass
    return 6

def make_board(r):
    return [[0] * 7 for i in range(r)]
