#------------------整数のリスト-----------------------
import sys
readline = sys.stdin.readline
xs = list(map(int, readline().replace('\n','').replace('\r','').split()))
                                                                        #空欄がないときは .split() を消す
#=====================================================

#------------------文字のリスト-----------------------
import sys
readline = sys.stdin.readline
xs = list(map(str, readline().replace('\n','').replace('\r','')))
                                                                    #空欄があるときは .split() をつける
#=====================================================

#------------------整数のタプル-----------------------
import sys
readline = sys.stdin.readline
xs = tuple(map(int, readline().replace('\n','').replace('\r','').split()))
                                                                        #空欄がないときは .split() を消す
#=====================================================

#------------------文字のタプル-----------------------
import sys
readline = sys.stdin.readline
xs = tuple(map(str, readline().replace('\n','').replace('\r','')))
                                                                    #空欄があるときは .split() をつける
#=====================================================

#------------------整数の集合-----------------------
import sys
readline = sys.stdin.readline
xs = set(map(int, readline().replace('\n','').replace('\r','').split()))
                                                                        #空欄がないときは .split() を消す
#=====================================================

#------------------文字の集合-----------------------
import sys
readline = sys.stdin.readline
xs = set(map(str, readline().replace('\n','').replace('\r','')))
                                                                    #空欄があるときは .split() をつける
#=====================================================

print(xs)