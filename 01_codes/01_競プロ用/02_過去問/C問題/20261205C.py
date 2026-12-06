# ----------------------------------------------------------------
def bfs(matrix,start_x,start_y,goal_x,goal_y,max_x,max_y) -> int: 

  # ------
  hardness = matrix[start_y][start_x]
  # ------

  directions = ((0,1),(0,-1),(1,0),(-1,0))
  que = [(start_x,start_y)]
  checkpoints = [[-1]*max_x for _ in range(max_y)]
  checkpoints[start_y][start_y] = 1
  values :list = [hardness]

  while len(que) > 0:

    #print(que)
    
    (y,x) = que.pop(0)

    #print("checkpoints",checkpoints)
    #print("pop",(y,x))

    for dx,dy in directions:
      x_dx = x + dx
      y_dy = y + dy
      if 0 <= y_dy <= max_y - 1 and 0 <= x_dx <= max_x - 1:
        if checkpoints[y_dy][x_dx] == -1:
          
          #print("(y_dy,x_dx)",(y_dy,x_dx))
          
          (true,values) = solver(matrix,checkpoints,x,y,x_dx,y_dy,values)
          if true:
            checkpoints[y_dy][x_dx] = checkpoints[y][x] + 1
            que.append((y_dy,x_dx))
          else:
            continue
        else:
          continue
      else:
        continue

  print("checkpoints",checkpoints)
  
  return checkpoints[goal_y][goal_x]

#-------------------------------------------------------
def solver(matrix,checkpoints,x,y,x_dx,y_dy,values :list) -> tuple:
  [hardness] = values
  checkpoint = checkpoints[y][x] + 1
  # print("square",checkpoints[y][x] + 1,"before_hardness",hardness,"now_hardness",matrix[y_dy][x_dx])
  if checkpoint%2 == 0:
    if matrix[y_dy][x_dx] < hardness:
      hardness = matrix[y_dy][x_dx]
      return (True, [hardness])
    else:
      return (False, values)
  else:
    if matrix[y_dy][x_dx] > hardness:
      hardness = matrix[y_dy][x_dx]
      return (True, [hardness])
    else:
      return (False, values)
# ---------------------------------------------------------

N = int(input())

A = list(list(map(int,input().split())) for i in range(N))

answer = bfs(A,0,0,N-1,N-1,N,N)

print(answer)