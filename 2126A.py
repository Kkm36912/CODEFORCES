t = int(input())
for i in range(t):
  x = input()
  small = x[0]
  for each in x:
    if each < small:
      small = each
  print(small)