from collections import deque
t = int(input())
for i in range(t):
  len_a = int(input())
  a = input()
  len_b_c = int(input())
  b = input()
  c = input()
  deque_a = deque(a)
  for j in range(len_b_c):
    if c[j] == "D":
      deque_a.append(b[j])
    elif c[j] == "V":
      deque_a.appendleft(b[j])
  print("".join(list(deque_a)))


