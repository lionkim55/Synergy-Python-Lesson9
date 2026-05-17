n = int(input("Введите количество чисел в 1-ом списке: "))

list1 = []

for i in range(n):
    number = int(input("Введите число из 1-го списка: "))
    list1.append(number)

m = int(input("Введите количество чисел во 2-ом списке: "))

list2 = []

for i in range(m):
    number = int(input("Введите число из 2-го списка: "))
    list2.append(number)

set1 = set(list1)
set2 = set(list2)

common_numbers = set1 & set2

print("Количество схожих чисел, которые есть в обоих списках:", len(common_numbers))