numbers = [1, 3, 5, 6, 9, 13, 19]

find = int(input("Enter the number to be searched: "))

top = len(list)-1
bottom = 0

found = False

while bottom <= top:
    middle = (top+bottom)//2

    if list[middle] < find:
        bottom = middle+1
    elif list[middle] > find:
        top = middle-1
    else:
        found = True
        print("Found number at index", middle)
        break