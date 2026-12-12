#----------(str)内包表記による行列作成(str)-------------------
import sys
def matrix(max_y):
    #y:縦(列)  
    readline = sys.stdin.readline
    return list(list(map(str, readline().replace('\n','').replace('\r',''))) for _ in [None]*max_y)
                                                                        #空欄があるときは .split() をつける
#=====================================================

#----------(int)内包表記による行列作成(int)-------------------
import sys
def matrix(max_y):
    #y:縦(列)  
    readline = sys.stdin.readline
    return list(list(map(int, readline().replace('\n','').replace('\r','').split())) for _ in [None]*max_y)
                                                                        #空欄があるときは .split() をつける
#=====================================================

max_y = int(input())

xs = matrix(max_y)

print(xs)

xs[0][0] = "?"
xs[1][1] = "?"

print(xs)

"""
Nが10^6 → O(N)かO(N*log(N))
Nが10^5 → O(N*log(N))かO(N*log2(N))
Nが3000 → O(N^2)
Nが300 → O(N^3)(シンプルな処理)
Nが100 → O(N^3)
Nが50 → O(N^4)
Nが20 → O(2^N)かO(N*(2^N))
"""