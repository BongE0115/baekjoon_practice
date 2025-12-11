while True:
  length = list(map(int, input().split()))
  if length[0] == 0 and length[1] == 0 and length[2] == 0:
    break
  elif length[0]**2 + length[1]**2 == length[2]**2:
    print("right")
  elif length[0]**2 + length[2]**2 == length[1]**2:
    print("right")
  elif length[1]**2 + length[2]**2 == length[0]**2:
    print("right")
  else:
    print("wrong")