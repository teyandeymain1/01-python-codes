# ----------------------------------------------------------------
def bfs(matrix, start_x, start_y, goal_x, goal_y, max_x, max_y, solver) -> int:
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
def solver(matrix, distance, x, y, x_dx, y_dy) -> bool:
    # 次に食べるマスが何個目か（1-indexed）
    next_step = distance[y][x] + 1
    current_val = matrix[y][x]
    next_val = matrix[y_dy][x_dx]

    # 偶数個目のマス：直前のマスより小さい（柔らかい）場合のみ移動可
    if next_step % 2 == 0:
        return next_val < current_val
    # 奇数個目のマス：直前のマスより大きい（固い）場合のみ移動可
    else:
        return next_val > current_val

#------------------------------------------------------- 
R,C = map(int, input().split())

sy,sx = map(int, input().split())

gy,gx = map(int, input().split())

A = list(list(input().strip()) for i in range(R))

answer = bfs(A,sx-1,sy-1,gx-1,gy-1,C,R,solver)

print(answer)
