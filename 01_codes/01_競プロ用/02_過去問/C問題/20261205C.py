# ----------------------------------------------------------------
def bfs(xs: list,
        x_start: int,
        y_start: int,
        x_goal: int,
        y_goal: int,
        x_max: int,
        y_max: int,
        solver) -> int:

  def adjacency_list(xs,distance,x,y):
    for (dx,dy) in ((0,1),(0,-1),(1,0),(-1,0)):
      x_dx = x + dx
      y_dy = y + dy
      if(0 <= x_dx <= x_max - 1
         and 0 <= y_dy <= y_max - 1
         and solver(xs,distance,x,y,x_dx,y_dy)):
        yield (y_dy,x_dx)
      else: pass  

  visited = [["initial"] * x_max for _ in range(y_max)]
  distance = [[-1] * x_max for _ in range(y_max)]
  parent = [[None] * x_max for _ in range(y_max)]
  visited[y_start][x_start] = "found"

  # スタート地点も1マス目としてカウント
  distance[y_start][x_start] = 1  
  
  que = [(y_start, x_start)]  
  
  while len(que) > 0:

    #print(que)

    (y,x) = que.pop(0)

    #print("distance",distance)
    #print("pop",(y,x))       
    
    for (y_dy,x_dx) in adjacency_list(xs,distance,x,y):

      #print("(y_dy,x_dx)",(y_dy,x_dx))
      
      if visited[y_dy][x_dx] == "initial":
        visited[y_dy][x_dx] = "found"
        distance[y_dy][x_dx] = distance[y][x] + 1
        parent[y_dy][x_dx] = (y, x)
        que.append((y_dy, x_dx))
      else: pass

    visited[y][x] = "completed"
  
  #print("result",distance)
  
  return distance[y_goal][x_goal]#,parent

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
