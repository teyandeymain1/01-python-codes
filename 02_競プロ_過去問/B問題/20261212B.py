#------------------文字のリスト-----------------------
import sys
readline = sys.stdin.readline
xs = list(map(str, readline().replace('\n','').replace('\r','')))
                                                                    #空欄があるときは .split() をつける
#=====================================================

answer = "".join(set(xs))

print(answer)