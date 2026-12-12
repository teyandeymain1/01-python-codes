# ----------------------------------------------------------------
def dfs(matrix: list,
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
        (y, x) = que.pop(0)

        for dx, dy in directions:
            x_dx = x + dx
            y_dy = y + dy
            if 0 <= x_dx <= max_x - 1 and 0 <= y_dy <= max_y - 1:
                if distance[y_dy][x_dx] == -1:
                    if solver(matrix, distance, x, y, x_dx, y_dy):
                        distance[y_dy][x_dx] = distance[y][x] + 1
                        que.append((y_dy, x_dx))

    return distance[goal_y][goal_x]

#-------------------------------------------------------
def solver(matrix: list,
           distance: list,
           x: int,
           y: int,
           x_dx: int,
           y_dy: int) -> tuple:

  pass


#------------------------------------------------------- 
R,C = map(int, input().split())

sy,sx = map(int, input().split())

gy,gx = map(int, input().split())

A = list(list(input().strip()) for i in range(R))

answer = dfs(A,sx-1,sy-1,gx-1,gy-1,C,R)

print(answer)
