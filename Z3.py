numbers = list(map(int, input("Введите числа через пробел: ").split()))
seen = set()

for i in range(len(numbers)):
    if numbers[i] in seen:
        print(f"{i + 1}) YES")
    
    else:
        print(f"{i + 1}) NO")
        seen.add(numbers[i])