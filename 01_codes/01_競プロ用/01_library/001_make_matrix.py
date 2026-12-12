import sys
#----------(str)内包表記による行列作成(str)-------------------
def matrix(max_y):
    #y:縦(列)  
    readline = sys.stdin.readline
    return list(list(map(str, readline().replace('\n','').replace('\r',''))) for _ in [None]*y)
                                                                        #空欄があるときは .split() をつける
#=====================================================


#----------(int)内包表記による行列作成(int)-------------------
def matrix(max_y):
    #y:縦(列)  
    readline = sys.stdin.readline
    return list(list(map(int, readline().replace('\n','').replace('\r','').split())) for _ in [None]*y)
                                                                        #空欄があるときは .split() をつける
#=====================================================

readline = sys.stdin.readline
max_y = int(input)
#引数が一つの時はここに , を入れること                      #空欄がないときは .split() を消す

xs = matrix(max_y)

print(xs)

xs[0][0] = "?"
xs[1][1] = "?"

print(xs)
