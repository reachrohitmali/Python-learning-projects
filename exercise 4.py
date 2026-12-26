# f(0) = 0
# f(1) = 1
# f(2) = f(1)-f(0)
# f(n) = f(n-1) + f(n-2)

def series(n):
      if n==0:
        return 0
      elif n==1:
          return 1
      else:
        return series(n-1) + series(n-2)
for i in range(0, 11):
    print(series(i))
    print(series(6))