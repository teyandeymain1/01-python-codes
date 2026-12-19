# ----------------------------------------------------------------
def dijkstra(xs: list,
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
         and solver(xs,distance,x,y,x_dx,y_dy) != -1):
        yield (y_dy,x_dx,solver(xs,distance,x,y,x_dx,y_dy))
      else: pass

  inf = float("inf")
  distance = [[inf] * x_max for _ in range(y_max)]  
  parent = [[None] * x_max for _ in range(y_max)]

  # スタート地点は0マス目としてカウント
  distance[y_start][x_start] = 0  

  visited = set()  
  que = [(y, x)
          for y in range(y_max)
            for x in range(x_max)]

  while len(que) > 0:

    #print(que)

    i_min = 0
    for i in range(1,len(que)):
      (y,x) = que[i]
      (y_min,x_min) = que[i_min]
      if distance[y][x] < distance[y_min][x_min]:
        i_min = i
      else: pass
    (y,x) = que.pop(i_min)
    visited.add((y, x))

    #print("distance",distance)
    #print("pop",(y,x))
    
    for (y_dy,x_dx,weight) in adjacency_list(xs,distance,x,y):

      #print("(y_dy,x_dx)",(y_dy,x_dx))

      if distance[y][x] + weight < distance[y_dy][x_dx]:      
        distance[y_dy][x_dx] = distance[y][x] + weight
        parent[y_dy][x_dx] = (y,x)
      else: pass

  #print("result",distance)

  if distance[y_goal][x_goal] == inf:
    return -1, parent
  else:
    return distance[y_goal][x_goal], parent

#-------------------------------------------------------
def solver(xs: list,
           distance: list,
           x: int,
           y: int,
           x_dx: int,
           y_dy: int) -> int:
    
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

answer = dijkstra(xs,
             x_start,
             y_start,
             x_goal,
             y_goal,
             x_max,
             y_max,
             solver) 

print(answer)
