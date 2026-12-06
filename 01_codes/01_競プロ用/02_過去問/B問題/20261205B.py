x,y = map(int, input().split())

z = x
count = 1

if x > y/2:
  while z < y:
    v = x/2
    x = v
    z += v
    count += 1
  print(count)
else:
  print(-1)