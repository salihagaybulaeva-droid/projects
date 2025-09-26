start = 25
end = 50
a = []

for i in range(start, end + 1):
    if i > 1:
        is_prime = True
        for j in range(2, i):
            if i % j == 0:
                is_prime = False
                break
        if is_prime:
            a.append(i)

print(a)
