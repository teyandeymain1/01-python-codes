# ----------------------------------------------------------------
def bfs(matrix,start_x,start_y,goal_x,goal_y,max_x,max_y) -> int: 

  # ------
  hoge = 0
  # ------

  directions = ((0,1),(0,-1),(1,0),(-1,0))
  que = [(start_x,start_y)]
  checkpoints = [[-1]*max_x for _ in range(max_y)]
  checkpoints[start_y][start_y] = 0
  
  # -----
  values :list = []

  while len(que) > 0:

    #print(que)
    
    (y,x) = que.pop(0)

    #print("checkpoints",checkpoints)
    #print("pop",(y,x))

    for dx,dy in directions:
      x_dx = x + dx
      y_dy = y + dy
      if 0 <= x_dx <= max_x - 1 and 0 <= y_dy <= max_y - 1:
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

  #print("checkpoints",checkpoints)
  
  return checkpoints[goal_y][goal_x]

#-------------------------------------------------------
def solver(matrix,checkpoints,x,y,x_dx,y_dy,values :list) -> tuple:
  if matrix[y_dy][x_dx] == ".":
    return (True,values)
  else:
    return (False,values)


#------------------------------------------------------- 
R,C = map(int, input().split())

sy,sx = map(int, input().split())

gy,gx = map(int, input().split())

A = list(list(input().strip()) for i in range(R))

answer = bfs(A,sx-1,sy-1,gx-1,gy-1,C,R)

print(answer)