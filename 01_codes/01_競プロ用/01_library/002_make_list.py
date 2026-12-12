import sys
#------------------整数のリスト-----------------------
readline = sys.stdin.readline
xs = list(map(int, readline().replace('\n','').replace('\r','').split()))
                                                                        #空欄がないときは .split() を消す
import sys
#------------------文字のリスト-----------------------
readline = sys.stdin.readline
xs = list(map(str, readline().replace('\n','').replace('\r','')))
                                                                    #空欄があるときは .split() をつける

#------------------整数のタプル-----------------------
readline = sys.stdin.readline
xs = tuple(map(int, readline().replace('\n','').replace('\r','').split()))
                                                                        #空欄がないときは .split() を消す
import sys
#------------------文字のタプル-----------------------
readline = sys.stdin.readline
xs = tuple(map(str, readline().replace('\n','').replace('\r','')))
                                                                    #空欄があるときは .split() をつける

#------------------整数の集合-----------------------
readline = sys.stdin.readline
xs = set(map(int, readline().replace('\n','').replace('\r','').split()))
                                                                        #空欄がないときは .split() を消す
import sys
#------------------文字の集合-----------------------
readline = sys.stdin.readline
xs = set(map(str, readline().replace('\n','').replace('\r','')))
                                                                    #空欄があるときは .split() をつける


print(xs)