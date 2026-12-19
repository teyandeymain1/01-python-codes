S = list(input())

T = list(input())

U = input()

def ff(S,T,U):
  answer = "No"
  for s in S:
    for t in T:
      if s + t == U:
        answer = "Yes"
      else:
        continue
  return answer

print(ff(S,T,U))