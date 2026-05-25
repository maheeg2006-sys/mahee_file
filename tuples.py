"""
#tuples

tuples are ordered(indexing)
tuples can have duplicacy
are heterogenous
are immutable"""


#t = () # empty tuples
"""
tup `= (2,1,3)
print(type(tup))



t = (1,2,3,4,5)
for  i in t: # direct loop 
    print(i)

for i in range(len(t)): # index loop
    print(i,t[i])    



for index , value in enumerate(t): # enumerate list mai bhi kaam karega
    print(index,value)
    """

# tuple mai indexing aur slicing hoti hai updation nhi hota
"""
t = (1,2,3,4,5)
print(t[2])
print(t[1:4])




#method of tuples


1.count()
2.index()


t = (1,2,2,2,3,3,4,5,4)
print(t.count(2))
print(t.count(3))

print(t.index(1))
print(t.index(2)) #first occurence of 2




t = (1,2,2,2,3,4,5,3,4)
print(3 in t)#membership operator
print(9 in t)


#tuple packing and unpacking  #sare value distribute ho jati hai
t = (1,2,3,4,5)
a,b,c,d,e = t # unpacking
print(a)
print(b)
print(c)
print(d)
print(e)


a = 1,2 # packing 


#star expression(*)
t = (1,2,3,4,5)
a,*b = t #first value a mai baki sare b mai
a,*b,c = t #first aur last value a,c mai aur baki value b mai
print(a)
print(b) #middle value extractition
priint(c)



#merge two tuples
t1 = (1,2,3)
t2 = (4,5,6)
print(t1+t2)
"""




