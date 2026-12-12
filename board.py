# check 4 in a row
def g(a, k):
    r = len(a)
    for i in range(r):
        for j in range(4):
            if a[i][j] == k and a[i][j+1] == k and a[i][j+2] == k and a[i][j+3] == k:
                return True
    for i in range(r - 3):
        for j in range(7):
            if a[i][j] == k and a[i+1][j] == k and a[i+2][j] == k and a[i+3][j] == k:
                return True
    for i in range(r - 3):
        for j in range(4):
            if a[i][j] == k and a[i+1][j+1] == k and a[i+2][j+2] == k and a[i+3][j+3] == k:
                return True
    for i in range(3, r):
        for j in range(4):
            if a[i][j] == k and a[i-1][j+1] == k and a[i-2][j+2] == k and a[i-3][j+3] == k:
                return True
    return False

def h(a):
    for j in range(7):
        if a[0][j] == 0:
            return False
    return True

# drop piece in col
def drop(a, x, k):
    for i in range(len(a) - 1, -1, -1):
        if a[i][x] == 0:
            a[i][x] = k
            return (i, x)
    return None
