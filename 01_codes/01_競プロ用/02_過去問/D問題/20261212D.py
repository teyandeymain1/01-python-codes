N = int(input())

#------------------整数のリスト-----------------------
import sys
readline = sys.stdin.readline
ps = list(map(int, readline().replace('\n','').replace('\r','').split()))
                                                                        #空欄がないときは .split() を消す
#=====================================================

print(ps)