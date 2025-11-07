# 1-m
for i in range(1, 31):
    if i % 2 == 0:
        print(i)
        continue


# 2-m
for i in range(1, 51):
    if i % 5 == 0:
        continue
    print(i)


# 3-m
for i in range(-10, 11):
    if i < 0:
        continue
    print(i)


# 4-m
sum= 0
for i in range(1, 101):
    if i % 3 == 0:
        continue
    sum += i

print(sum)
