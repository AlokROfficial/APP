num = 1

for i in range(1, 5):
    for j in range(i):
        if num > 10:
            break
        print(num, end=" ")
        num += 1
    print()