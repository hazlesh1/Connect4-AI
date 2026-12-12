# a is board, b is turn, c is winner, d is draw, e is last move, f reset, g win check, h draw check, z difficulty, r rows
import random
from flask import Flask, render_template, request, redirect
from board import g, h, drop
from ai import pick
from stats import load, add, clear
from rows import ROWS, check_rows, make_board

app = Flask(__name__)

depths = {"easy": 2, "medium": 4, "hard": 6}
r = 6
a = make_board(r)
b = 1
c = 0
d = False
e = (-1, -1)
z = "medium"
s0 = 1


def f():
    global a, b, c, d, e, s0
    a = make_board(r)
    # random starting player
    b = random.choice([1, 2])
    s0 = b
    c = 0
    d = False
    e = (-1, -1)
    if b == 2:
        m = pick(a, 2, depths[z])
        e = drop(a, m, 2)
        b = 1


f()


@app.route("/", methods=["GET", "POST"])
def index():
    global b, c, d, e, z, r
    if request.method == "POST":
        if "diff" in request.form and request.form["diff"] in depths:
            z = request.form["diff"]
        if "rows" in request.form:
            nr = check_rows(request.form["rows"])
            if nr != r:
                r = nr
                f()
                return redirect("/")
        if "reset" in request.form:
            f()
        elif "clear_stats" in request.form:
            clear()
        elif c == 0 and not d and b == 1 and "col" in request.form:
            x = int(request.form["col"])
            if 0 <= x <= 6 and a[0][x] == 0:
                e = drop(a, x, 1)
                if g(a, 1):
                    c = 1
                    add("wins")
                elif h(a):
                    d = True
                    add("draws")
                else:
                    b = 2
                    m = pick(a, 2, depths[z])
                    e = drop(a, m, 2)
                    if g(a, 2):
                        c = 2
                        add("losses")
                    elif h(a):
                        d = True
                        add("draws")
                    else:
                        b = 1
        return redirect("/")
    return render_template(
        "index.html", a=a, b=b, c=c, d=d, e=e, z=z, r=r, rows=ROWS, s0=s0, st=load()
    )


if __name__ == "__main__":
    app.run(debug=True)
