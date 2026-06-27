def winner(n):
  if n%3==0:
    return 'Second'
  else:
    return 'First'

t = int(input())
for i in range(t):
  n = int(input())
  print(winner(n))
