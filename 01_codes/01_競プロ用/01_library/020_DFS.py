# ----------------------------------------------------------------
def dfs(xs: list,
        start_x: int,
        start_y: int,
        goal_x: int,
        goal_y: int,
        max_x: int,
        max_y: int,
        solver) -> int:

  directions = ((0, 1), (0, -1), (1, 0), (-1, 0))
  que = [(start_y, start_x)]
  distance = [[-1] * max_x for _ in range(max_y)]
  
  # スタート地点も1マス目としてカウント
  distance[start_y][start_x] = 1

  while len(que) > 0:
    (y, x) = que.pop()

    for dx, dy in directions:
      x_dx = x + dx
      y_dy = y + dy
      if 0 <= x_dx <= max_x - 1 and 0 <= y_dy <= max_y - 1:
        if distance[y_dy][x_dx] == -1:
          if solver(xs, distance, x, y, x_dx, y_dy):
            distance[y_dy][x_dx] = distance[y][x] + 1
            que.append((y_dy, x_dx))

  print(distance)
  
  return distance[goal_y][goal_x]

#-------------------------------------------------------
def solver(xs: list,
           distance: int,
           x: int,
           y: int,
           x_dx: int,
           y_dy: int) -> bool:
    
  pass

#------------------------------------------------------- 

#----------(str)内包表記による行列作成(str)-------------------
import sys
def matrix(max_y):
    #y:縦(列)  
    readline = sys.stdin.readline
    return list(list(map(str, readline().replace('\n','').replace('\r',''))) for _ in [None]*max_y)
                                                                        #空欄があるときは .split() をつける
#=====================================================

max_y,max_x = map(int, input().split())

start_y,start_x = 0,0

goal_y,goal_x = 0,0

xs = matrix(max_y)

#print(xs)

for y in max_y:
  for x in max_x:
    if xs[y][x] == "s":
      start_y,start_x = y, x
    elif xs[y][x] == "g":
      goal_y,goal_x = y, x

print(start_y,start_x)
print(goal_y,goal_x)

answer = dfs(xs,
             start_x,
             start_y,
             goal_x,
             goal_y,
             max_x,
             max_y,
             solver) 

print(answer)
