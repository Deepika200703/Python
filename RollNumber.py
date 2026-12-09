roll = [101,105,102,108,103]
x = int(input())
if x in roll:
  print("position", roll.index(x))
else:
  print("absent")