#write a program to find max or min value 
mylist =[5, 3, 9, 2, 8]
max = min = mylist[0]#max=9,min=3
for i in range(len(mylist)):#i=2 < 5
    if mylist[i]>max:
        max = mylist[i]
    if mylist[i]<min:
        min = mylist[i]
print("Max =",max)
print("Min =",min)

#WAP to find second largest element 
mylist =[5, 3, 9, 2, 8]
mylist.sort()
print(mylist[-2])

#remove a duplicate from unsorted array
mylist =[3,2,3,1,2,4]
for i in range(len(mylist)):
    for j in range(i+1, len(mylist)-1):
        if mylist[i] ==mylist[j]:
            del mylist[j]
print(mylist)

#interaction of two array
A =[1,2,2,1]
B = [2,2]
C = []
for i in range(len(B)):
    if B[i] in A and B[i] not in C:
        C.append(B[i])
print(C)       

#Array rotation
mylist = [1,2,3,4,5]
k = 3
mylist = mylist[k:]+ mylist[:k]
print(mylist)

#find majority element
arr = [3, 3, 4, 2, 4, 4, 2, 4, 4]
n = len(arr)
for i in arr:
    count = arr.count(i)
    if count > n // 2:
        print("Majority Element:", i)
        break

#moves zero to the end 
A =[0,1,0,3,12]
for i in A:
    if i ==0:
        A.remove(i)
        A.append(i)
print(A)

#Dutch national flag promblem
arr = [2, 0, 1, 2, 1, 0]
low = mid = 0
high = len(arr)-1
while mid <= high:
    if arr[mid] == 0: arr[low], arr[mid] = arr[mid], arr[low]; low += 1; mid += 1
    elif arr[mid] == 1: mid += 1
    else: arr[mid], arr[high] = arr[high], arr[mid]; high -= 1
print(arr)

#find intersection of three array
A = [1,2,3]
B = [2,3,4]
C = [3,4,5]
for i in A:
    if i in B and i in C:
     print(i)

#spiral matrix traversal
matrix = [[1,2,3], [4,5,6], [7,8,9]]
while matrix:
    print(*matrix.pop(0), end=" ")
    matrix = list(zip(*matrix))[::-1] if matrix else []

#maximum consecutive ones
arr = [1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1]
count = 0
maximum = 0
for i in arr:
    if i == 1:
        count += 1
        if count > maximum:
         maximum = count
    else:
        count = 0
print(maximum)

#check for palindrom list 
A =[1,2,3,2,1]
if A == A[::-1]:
    print("palindrom")
else:
    print("Not palindrom")

#merge the two sorted list
A = [1, 3, 5]
B = [2, 4, 6]
C = A+B
C.sort()
print(C)

#count the occurance of a list
arr = [1, 2, 2, 3, 4, 2]
num = 2
count = 0
for i in arr:
    if i == num:
        count += 1
print(count)

##string promblems##

#remove duplicate
string = "programming"
newstring =""
for i in string:
    if i not in newstring:
        newstring += i
print(newstring)

#Count substrings in a string 
A = "abababab"
element = "ab"
count = A.count(element)
print(count)

#reverse a string
s = "hello world"
result = ""
for i in s:
    if i != " ":
        result += i
print(result)

#count words in a string 
s = "this is a sentence"
count = 1
for i in s:
    if i == " ":
        count += 1
print(count)

#title case a sentence
s = "this is a test"
result = ""
for i in range(len(s)):
    if i == 0 or s[i-1] == " ":
        result += chr(ord(s[i]) - 32)
    else:
        result += s[i]
print(result)

#count consecutive
s = "aaabbbcccc"
result = ""
count = 1
for i in range(len(s)):
    if i < len(s)-1 and s[i] == s[i+1]:
        count += 1
    else:
        result += s[i] + str(count)
        count = 1
print(result)

