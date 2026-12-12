from easyAI import TwoPlayerGame, Negamax, AI_Player, Human_Player
from board import g, h

def score(a, p):
    r = len(a)
    o = 2 if p == 1 else 1
    s = 0
    for i in range(r):
        if a[i][3] == p: s += 3
        elif a[i][3] == o: s -= 3

    # loop board
    for i in range(r):
        for j in range(7):
            for dr, dc in ((0, 1), (1, 0), (1, 1), (-1, 1)):
                if 0 <= i + 3 * dr < r and 0 <= j + 3 * dc < 7:
                    w = [a[i + k * dr][j + k * dc] for k in range(4)]
                    cp = w.count(p)
                    co = w.count(o)
                    if cp == 3 and co == 0: s += 10
                    elif cp == 2 and co == 0: s += 2
                    elif co == 3 and cp == 0: s -= 12
                    elif co == 2 and cp == 0: s -= 2
    return s

class G(TwoPlayerGame):
    def __init__(self, players, a, b):
        self.players = players
        self.a = [r[:] for r in a]
        self.current_player = b
        self.m = []

    def possible_moves(self):
        return [j for j in (3, 2, 4, 1, 5, 0, 6) if self.a[0][j] == 0]

    def make_move(self, j):
        for i in range(len(self.a) - 1, -1, -1):
            if self.a[i][j] == 0:
                self.a[i][j] = self.current_player
                self.m.append((i, j))
                return

    def unmake_move(self, j):
        i, col = self.m.pop()
        self.a[i][col] = 0

    def lose(self):
        return g(self.a, self.opponent_index)

    def is_over(self):
        return self.lose() or h(self.a)

    def scoring(self):
        if self.lose():
            return -1000
        return score(self.a, self.current_player)

# get best move using negamax + alpha beta
def pick(a, b, d):
    algo = Negamax(d)
    game = G([Human_Player(), AI_Player(algo)], a, b)
    return game.get_move()
