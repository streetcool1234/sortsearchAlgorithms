numbers = [1, 3, 5, 6, 9, 13, 19]

find = int(input("Enter the number to be searched: "))

found = False
while not found:
    middle = len(list)//2
    if list[middle] < find:
        del list[0:middle]
    elif list[middle] > find:
        del list[middle:len(list)-1]
    else:
        print("Found at index", middle)
        found = True