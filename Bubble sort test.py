import random
y = 10
item=[random.randint(0,100) for x in range(y)]#random number unordered list
n = len(item)-1 # length of the list minus 1 


for x in range(0,n): #for loop
    for index in range(0,n): #for lopp inside a for loop
        if item[index] > item[index+1]: # compares the first item in the list with the second
            item[index],item[index+1] = item[index+1],item[index]# swaps if the first item is bigger than the second

print(item)
