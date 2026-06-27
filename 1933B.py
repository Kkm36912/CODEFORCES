def minimumMoves(rem, sum_arr, arr):
  if rem == 0:
    return 0
  elif rem == 1:
    for elem in arr:
      if (sum_arr - elem)%3 == 0:
        return 1
    return 2
  elif rem == 2:
    for elem in arr:
      if (sum_arr - elem)%3 == 0:
        return 1 
    return 1

t = int(input())
for i in range(t):
  n = int(input())
  arr = list(map(int, input().split(" ")))
  sum_arr = sum(arr)
  rem = sum_arr%3
  print(minimumMoves(rem, sum_arr, arr))
