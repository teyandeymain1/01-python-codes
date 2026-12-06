def bfs(matrix,start_x,start_y,goal_x,goal_y,max_x,max_y): 

  directions = ((0,1),(0,-1),(1,0),(-1,0))

  Q = [(start_x,start_y)]

  checkpoints = [[0]*max_x for _ in range(max_y)]

  while len(Q) > 0:

    print(Q)
    
    (y,x) = Q.pop(0)

    for dx,dy in directions:
      x_dx = x + dx
      y_dy = y + dy
      if not(0 <= y_dy < max_y and 0 <= x_dx < max_x):
        if checkpoints[y_dy][x_dx] == 0:
          if solver(matrix,y_dy,x_dx,goal_x,goal_y):
            checkpoints[y_dy][x_dx] = checkpoints[y][x]
            Q.append((y_dy,x_dx))
          else:
            continue
        else:
          continue
      else:
        break

  return checkpoints[y_dy][x_dx]

def solver(matrix,checkpoints,y_dy,x_dx,goal_x,goal_y):
  pass

N = int(input())

A = list(list(map(int,input().split())) for i in range(N))

answer = bfs(A,0,0,N-1,N-1,N,N)