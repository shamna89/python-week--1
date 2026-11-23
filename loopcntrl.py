# //break
for i in range(1,6):
    if i==3:
        break
    print(i)

    # LIST(SLICE)
    numbers =[10,20,30,40,50]
    print (numbers[1:4])
    # output=[20, 30, 40]

# ////
numbers =[10,20,30,40,50]
print(numbers[:3])
# output=[10, 20, 30]

# SORT//
numbers =[40,20,10,30,50]
numbers.sort()
print(numbers)
# output=[10, 20, 30, 40, 50]

# reverse
numbers =[40,20,10,30,50]
numbers.sort(reverse=True)
print(numbers)
# output=[50, 40, 30, 20, 10]

fruits=["apple","orange","melon","berry"]
fruits.sort()
print(fruits)

# ////
for i in range(1,5):
    if i==2:
        print("two")
    elif i==4:
        break
    else:
        print(i)    