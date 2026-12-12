#A,B = map(int, input().split())

#C = list(input().strip())

#D = list(map(int, input().split()))

#E = list(list(input().strip()) for i in range(R))

string = list("JNPGCZBUXHJAVWXGWIZAXTIQYMRRSSYDNUWCJYVZVZZCYZYKWUMOJNZYUJIKCWXUVDDNOYJDXYIXADXJYZNZTSNQDXGUBYSZPRCRPQYIPTXCSIHNZXWFWSQKVYOHWIZJYWZDQSLPIFXRYWYLXWWYDCBWIKJQGWSUXPHCORZXSXLWWOIZPIMQXCWVCMAYWKKPRNWAYYATXCHQCZKTIWIRLOZVQWKXZGYRZUQJXDJQQYMYLNBZXWWMJXPZXKYPGWRETBPPDHUMQMKNUYHFGQKHMYKJKWYTIBZSTOZFHLQVYXLGCNIEXQFAGBWAFMXSWXTCWZKXSAXUZFLUYPWIGKWYUDTOOYYWZYQZXDVJSYSTGJWXNZGZOZSZCXCHZERWCIWYTIPQRWXZWCYYQYUWTNGZXZUBYKYVZWPEKOYZNWKYGPOYXLTWYYTAFYXPXXQWCWSZLMXRGKVCCWLANWWCBZYWLIRYGJRHMKWVBWXWGRLETQNZHYAQUTZK")

string_without_w = list()

for a in string:
  if a == "W":
    continue
  else:
    string_without_w.append(a)

#print(string_without_w)

for i in range(len(string_without_w)-3):
  if string_without_w[i] == "X" and string_without_w[i+3] != "X":
    string_without_w[i+3] = "E"
  else:
    continue

#print(string_without_w)

answer = list()

for i in range(len(string_without_w)):
  if string_without_w[i-1] == "Y" and string_without_w[i] == "Z":
    answer.pop(-1)
    answer.append("E")
  else:
    answer.append(string_without_w[i])

#print(answer[226:231])

int_list = []

def root(n):
  for i in range(n+1):
    if (i)*(i) >= n:
      return i-1
    else:
      continue

print(root(2))

for i in range(1,2000000):
  s = sum(int_list)
  if s >= 2000000:
    answer = s
    break
  else:
    int_list.append(root(i))

print(answer)