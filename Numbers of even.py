n = [10, 15, 22, 7, 8, 9]
even = []
odd = []
for i in n:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("even:", even)
print("odd:", odd)