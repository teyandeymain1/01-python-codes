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

  color = [["WHITE"] * x_max for _ in range(y_max)] # WHITE は未発見
  distance = [[-1] * x_max for _ in range(y_max)]
  pi = [[None] * x_max for _ in range(y_max)] # 頂点 v の親頂点の集合
  color[y_start][x_start] = "GRAY" # GRAY は発見済みだが、隣接頂点の探索が未完了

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
      
      if color[y_dy][x_dx] == "WHITE":
        color[y_dy][x_dx] = "GRAY"
        distance[y_dy][x_dx] = distance[y][x] + 1
        pi[y_dy][x_dx] = (y, x)
        que.append((y_dy, x_dx))
      else: pass

    color[y][x] = "BLACK" # BLACK は隣接頂点の探索がすべて完了
  
  #print("result",distance)
  
  return distance[y_goal][x_goal],pi

#-------------------------------------------------------
def solver(xs: list,
           distance: list[list[int]],
           x: int,
           y: int,
           x_dx: int,
           y_dy: int) -> bool:
  
  pass

#------------------------------------------------------- 

#----------(str)内包表記による行列作成(str)-------------------
import sys
def matrix(y_max):
    #y:縦(列)  
    readline = sys.stdin.readline
    return list(list(map(str, readline().replace('\n','').replace('\r',''))) for _ in [None]*y_max)
                                                                        #空欄があるときは .split() をつける
#=====================================================

y_max,x_max = map(int, input().split())

y_start,x_start = map(int, input().split())

y_goal,x_goal = map(int, input().split())

xs = matrix(y_max)

#print(xs)

answer,pi = bfs(xs,
                    x_start,
                    y_start,
                    x_goal,
                    y_goal,
                    x_max,
                    y_max,
                    solver) 

print(answer)
