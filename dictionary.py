"""
d = {"one":1,"two":2,"three":3}
print(d)



d1 = {1:10,2:20,3:30}
d2 = {4:40,5:50,6:60}

for i in d1:
  # print(i)
  print(d1[i])





 # Adding new key

d1 = {1:10,2:20,3:30}
d1[4] = 40
print(d1)



# Updating existing key

d1 = {1:10,2:20,3:30}
d1[1] = 100
print(d1)





# Deleting key
d1 = {1:10,2:20,3:30}
del d1[1]
print(d1)



#methods



d1.fromkeys([1,2,3,4],10)
print(d1)

#print(d1.fromkeys([1,2,3,3],10))



d1 = {1:10,2:20,3:30}
print(d1.get(2))


d1 = {1:10,2:20,3:30}
print(d1.items())



# pop
d1 = {1:10,2:20,3:30}
print(d1.pop(2))
print(d1)




# popitem
d1 = {1:10,2:20,3:30}
print(d1.popitem())
print(d1)



# setdefault
d1 = {1:10,2:20,3:30}
print(d1.setdefault(4,40))
print(d1)




# Update
d1 = {1:10,2:20,3:30}
d2 = {4:40,5:50,6:60}
d1.update(d2)
print(d1)



# Add d2 in d1 usin loops
d1 = {1:10,2:20,3:30}
d2 = {4:40,5:50,6:60}

for i in d2:
  d1[i] = d2[i]
print(d1) 



d1 = {1:10,2:20,3:30}
d2 = {3:40,5:50,6:60}   #takes 40 instead of 30
for i in d2:
  d1[i] = d2[i]
print(d1)




# updating values and adding values of same keys
d1 = {1:10,2:20,3:30}
d2 = {3:40,5:50,6:60}
for i in d2:
  if i in d1:
    d1[i] += d2[i]
  else:
    d1[i] = d2[i]
print(d1)





d1 = {1:10,2:20,3:30}
d2 = {3:40,5:50,6:60}
for i in d2:
  if i in d1.keys():
    d1[i] = d1[i] + d2[i]
  else:
    d1[i] = d2[i]
print(d1)



# Count occurance of all the values.

l = [1,1,1,2,2,2,2,2,2,3,3,3,3,4,4,4,4,4,5,5,5,5,6,6,6,7,7,7,8,8,9,9,0,0]
d = {}
for i in l:
  if i in d:
    d[i] += 1
  else:
    d[i] = 1
print(d)



#diff. way
l = [1,1,1,2,2,2,2,2,2,3,3,3,3,4,4,4,4,4,5,5,5,5,6,6,6,7,7,7,8,8,9,9,0,0]
d = {}
for i in l:
  if i in d.keys():
    d[i] += 1
  else:
    d[i] = 1
print(d)


l = [1,2,3,1,2,3,4,1,2]
d = {}
for i in l:
  if i in d.keys():
    d[i] += 1
  else:
    d[i] = 1
print(f'frequency of all the elements are {d}')





a = {1:10,2:20,3:30}
b = {3:40,5:50,6:60}

for i in b:
    if i in a.keys():
        a[i] = a[i] + b[i]
    else:
        a[i] = b[i]

print(a)           


 #leetcode



#divide array in pairs of n = 2

# Problem no. :- 2206

l = [3,2,3,2,2,2]
d = {}
for i in l:
  if i in d:
    d[i] += 1
  else:
    d[i] = 1

for i in d.values():
  if i % 2 != 0:
    print("Not Pair")
  else:
    print("Pair")




# Problem no. :- 2341

l = [1,3,2,1,3,2,2]
d = {}
for i in l:
  if i in d:
    d[i] += 1
  else:
    d[i] = 1
pairs = 0
leftovers = 0
for i in d.values():
  if i % 2 == 0:
    pairs += i//2. # to calculate pairs we use //
    leftovers += i % 2.  # to calculate leftovers we use %
return[pairs,leftovers]



# Problem no.:- 2357

num = [1,3,5,0,5]
l = []
for i in num:
  if i in l:
    continue
  elif i == 0:
    continue
  else:
    l.append(i)
print(l)



# Problem no.:- 2293

nums = [1,3,5,2,4,8,2,2]
while len(nums) > 1:
  newNums = []
  for i in range(len(nums)//2):
    if i % 2 == 0:
      newNums.append(min(nums[2 * i],nums[2 * i + 1]))
    else:
      newNums.append(max(nums[2 * i],nums[2 * i + 1]))
  nums = newNums
print(nums)

"""