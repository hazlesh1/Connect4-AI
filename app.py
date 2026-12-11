from flask import Flask, render_template, request, redirect

app = Flask(__name__)

a = [[0]*7 for i in range(6)]
b = 1
c = 0
d = False
e = (-1, -1)

def f():
  global a, b, c, d, e
  a = [[0]*7 for i in range(6)]
  b = 1
  c = 0
  d = False
  e = (-1, -1)

def g(k):
   for i in range(6):
       for j in range(4):
           if a[i][j] == k and a[i][j+1] == k and a[i][j+2] == k and a[i][j+3] == k:
               return True
   for i in range(3):
      for j in range(7):
          if a[i][j] == k and a[i+1][j] == k and a[i+2][j] == k and a[i+3][j] == k:
              return True
   for i in range(3):
       for j in range(4):
           if a[i][j] == k and a[i+1][j+1] == k and a[i+2][j+2] == k and a[i+3][j+3] == k:
               return True
   for i in range(3, 6):
       for j in range(4):
           if a[i][j] == k and a[i-1][j+1] == k and a[i-2][j+2] == k and a[i-3][j+3] == k:
               return True
   return False

def h():
  for j in range(7):
    if a[0][j] == 0:
      return False
  return True

@app.route("/", methods=["GET", "POST"])
def index():
   global b, c, d, e
   if request.method == "POST":
       if "reset" in request.form:
         f()
       elif c == 0 and not d and "col" in request.form:
           e = (-1, -1)
           x = int(request.form["col"])
           if 0 <= x <= 6 and a[0][x] == 0:
               for i in range(5, -1, -1):
                  if a[i][x] == 0:
                      a[i][x] = b
                      e = (i, x)
                      break
               if g(b):
                   c = b
               elif h():
                   d = True
               else:
                   b = 2 if b == 1 else 1
       return redirect("/")
   return render_template("index.html", a=a, b=b, c=c, d=d, e=e)

if __name__ == "__main__":
    app.run(debug=True)
