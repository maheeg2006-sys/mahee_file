#list

# for creating  list you have  to use  square brackets([])
# for use to store multiply item, variable
l = [12,13,14,15,16]

#special  powers 

#1 - hetrogeneous nature
# means it can store  any kind  of data types at once
#ex;-
#l = [12,"hello",12.67,True,print()]

#2 - ordered
#every  element in list has a designated position



#3 - matable nature
#you can change anything  inside the list at any point  of time

#4 - duplicate
# you can store  duplicate  element inside  list


## reading  a 
"""
a = [10, 20,30,40,50]

print(a)
print(a[4],a[-1])"""
"""

#updating a list
a = [10,20, 30,40,50]
a[-1] = 70
print(a)

"""




# delete 
"""
a = [10,20,30,40,50,]
# you can delete  a single element and entire list
del a[-1]       
# yadi puri value ko delete karna hai toh bus a likh do

print(a)"""


"""
# creating  loops on list

a = [10,20,30,40,50]

#based on values
for i in a:
    print(i)
# here you will acess all the values 10,20,30,40,50


#based on indexs
# for i in range(0,5):
    print(a[i])
#only i likhenge toh index number bus print hoga
# this loop can access your index aswell as your values and it gives more comtrol over your list    

#methods
a = [1,2,3,4]
a.append(5)
print(a)
"""
"""
l = []
for i in range(10,51,10):
    l.append(i)

print(l)
"""
"""
a = [10,20,30,40,50]

a.insert(2,30)
print(a)
"""
"""
a = [10,20,30]

a.clear()
print(a)


a = [10,20,30]
a.pop(1)#this will remove via index
 # you can saved this item
 a.remove(10)#this will remove via value
print(a)

# pop mai indexing ko use karenge
#remove mai direct word likh thay like- 10,20

a = [10,20,30,40,50]
print(a.index(50))

a = [10,20,50,30,20]
a.sort()
print(a)
"""

#count
#reverse

"""
a = int(input("how many element your want:"))
l = []
for i in range(a):
    z = int(input("tell your numbers:"))
    l.append(z)

print(l)
"""
"""
a = eval(input("tell your str"))
# evaluate ek function hai jo list mai bhi use hoga dictionary mai bhi aur data type mai loop chlane ke jarurat nahi padegi
print(a)
"""""



"""
a = [10,20,30,40,50]
l = []
for i in range(len(a)-1,-1,-1):
    l.append(a[i])
print(l)    """


""""
a = [10,50,20,30,40]

z =len(a)-1

for i in range (len(a)//2):
    a[i],a[z] = a[z],a[i]
    z = z -1
    
print(a)    

"""


# print positive element and negative element of a list
"""
a =[1,2,-4,-2,1,-5,-2,12,45,8]

for i in a:
    if i >= 0:
      print(i)

for i in a:
   if i < 0:
      print(i)"""

#Bubble sort
"""
a = [56,12,89,23,56,90,13]

for j in range(0,len(a)-1):
 for i in range(0,len(a)-1): 
    if a [i] > a[i+1]:
        a[i],a[i+1] = a[i+1],a[i]

print(a)  """      

#find the greatest  element and print its index 100
"""
a = [12,56,23,89,23,1,45,7,8,4,23]

largest = a[0]
index = 0
for i in range (1,len(a)):
    if a[i] > largest:
        largest =a[i]
        index = i

print(f"largest element is {largest} at index {index}") 



"""
"""
# Second largest value

l=[1,16,17,23,2,45,89]

largest = l[0]
s_largest = l[0]
for i in l:
    if i > largest:
        s_largest = largest
        largest = i
print(largest)
print(s_largest)


#second_largest_index - 


l = [1,16,17,23,2,89,45]
largest_index = 0
largest = l[0]
s_largest = l[0]
second_largest_index = 0

for i in range(1,len(l)):
    if l[i] > largest:
        s_largest = largest
        largest = l[i]
        second_largest_index = largest_index
        largest_index = i

    elif l[i] > s_largest:
        s_largest = l[i]
        s_largest_index =i
print(f'largest element is {largest} and its index is {largest_index}')
print(f'second largest element is {s_largest} and its index is {s_largest_index}')        
"""
#for finding smallest and s_smallest-> you will pick greater value
#for 



#smallest and second smallest






#check if list is sorted or not
"""

l = [1,2,3,4,5,6,7] 

for i in range(len(l)-1):
    if l[i] > l[i+1]:
        print("list is not sorted")
        break
    else:
        print("list is sorted")

"""

"""
#paillndrom

l = [2,3,15,15,3,2] #left to right or right to left
#print(l[len(1)-1])
for i in range(len(l)):
    print(i,len(l)-1-i)



#same code diff way


l = [2,3,15,15,3,2]
for i in range (len(l)//2):
    if l[i] != l[len(l)-1-i]:
        print("list is not paillindrome")
        break
    else:
        print("list is pallindrom")
"""



"""
1) take n as input from User
2)create an list of size n
3) take input for each element



n = int[input("enter the size of list")]
l = []
sum = 0
for i in range(n):
 inputs = int(input(f'enter the element at index{i}:'))
 sum += inputs
 l.append(inputs)
 print(l)
 print(sum)

"""


#single line code
"""
lst = list(map(int,input("Enter elements:"),split))
print(lst)

# map (data_types,input)
#split(seperates all the values and digits)
#list(convert the values in the form of list data structure)
"""

#sabe pehle inputs accepts -> har input split hoga -> inputs will
#  be type casted in the form of int -> wwe stored all the int values inside a list


#leet code que

#Rotate a list any k elements
l = [1,2,3,4,5] #o//p = k=2 [4,5,1,2,3]

k =2 # jitne k ki value rahegi utne hi value aanege shift hogi

for i in  range(k):   #i->0,1
    last = l[-1]      #last value 5
    for j  in range (len(l)-1,0,-1): 
        l[j] = l[j-1]
    l[0] = last
print(l)     


#assign all the 0 at the end of the list

l = [0,1,0,3,12]
j = 0
for i in range(len(l)):
    if  l[i] != 0:
        l[i],l[j] = l[j],l[i]
        j = j + 1
print(l)        



#