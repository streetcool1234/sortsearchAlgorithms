numbers = [1, 3, 5, 2, 6]

find = int(input("Enter the number to be searched: "))

for i in range(len(list)):
    if list[i] == find:
        print("Found at index", i)
        break