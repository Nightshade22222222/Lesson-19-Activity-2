L = [4, 5, 6, 7, 8, 1, 2, 9, 10]
print("Original List: ", L)
count = 0
for i in L:
    count += 1
avg = count/len(L)
print("Sum = ", count)
print("Average =" , avg)
L.sort()
print("Smallest element is: ", L[0])
print("Largest element is: ", L[-1])