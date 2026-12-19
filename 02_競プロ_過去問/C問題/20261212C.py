# 解けんかった

N = int(input())

#------------------整数のリスト-----------------------
import sys
readline = sys.stdin.readline
S = list(map(int, readline().replace('\n','').replace('\r','')))
                                                                        #空欄がないときは .split() を消す
#=====================================================

prefix_sum = [0]*(N + 1)

for i in range(N):
  prefix_sum[i + 1] = prefix_sum[i] + S[i]

#print(prefix_sum)

K = prefix_sum[N]

maximum_of_ones = 0

for i in range(N - K + 1):
  ones_in_range = prefix_sum[i + K] - prefix_sum[i]
  if ones_in_range > maximum_of_ones:
    maximum_of_ones = ones_in_range

print(K - maximum_of_ones)