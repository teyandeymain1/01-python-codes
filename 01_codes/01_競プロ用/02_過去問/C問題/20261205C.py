# ----------------------------------------------------------------
def bfs(M: list,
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

    #print(que)

    (y, x) = que.pop(0)

    #print("distance",distance)
    #print("pop",(y,x))

    for dx, dy in directions:
      x_dx = x + dx
      y_dy = y + dy
      if 0 <= x_dx <= max_x - 1 and 0 <= y_dy <= max_y - 1:
        if distance[y_dy][x_dx] == -1:

          ##print("(y_dy,x_dx)",(y_dy,x_dx))

          if solver(M, distance, x, y, x_dx, y_dy):
            distance[y_dy][x_dx] = distance[y][x] + 1
            que.append((y_dy, x_dx))

  #print("result",distance)
  
  return distance[goal_y][goal_x]

#-------------------------------------------------------
def solver(M: list,
           distance: int,
           x: int,
           y: int,
           x_dx: int,
           y_dy: int) -> bool:

  next_grit = distance[y][x] + 1
  now_hardness = M[y][x]
  next_hardness = M[y_dy][x_dx]

  if next_grit%2 == 0:
    return next_hardness < now_hardness
  else:
    return next_hardness > now_hardness

#------------------------------------------------------- 

#----------(int)内包表記による行列作成(int)-------------------
import sys
def matrix(max_y):
    #y:縦(列)  
    readline = sys.stdin.readline
    return list(list(map(int, readline().replace('\n','').replace('\r','').split())) for _ in [None]*max_y)
                                                                        #空欄があるときは .split() をつける
#=====================================================

N = int(input())

max_y,max_x = N,N

start_y,start_x = 0,0

goal_y,goal_x = N-1,N-1

M = matrix(max_y)

answer = bfs(M,
             start_x,
             start_y,
             goal_x,
             goal_y,
             max_x,
             max_y,
             solver) 

print(answer)
