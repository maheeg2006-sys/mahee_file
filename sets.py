""" 
unordered   (no indexing )
semi mutable (can add but canot change existing value)
unique element  (no duplicate)
hetrogeneous   (can contain different data types)"""


""" a = []
    b = {}   
    c = set()# type conversation
    """

#empty curely braket are dic. aur yadi koi value rakh de uske ander toh woh set ban jata hai

"""
methods in sets
add()
remove()
pop()
clear()
update()
append()
"""


"""
#1).add()     #for adding single element/value
s = {1,2,3,4,5,6}
s.add(8)



#2).update()   #for adding multiple element / value. but present in set
s = {1,2,3,4,5,6}
s.update([7,8,9])
print(s)


#3). remove()  # yadi koi value set mai present nhi hogi aur usko remove karo gay toh error aayega  
s = {1,2,3,4,5,6}
s.remove(1,2,3)
print(s)


#4). discard() # yadi koi value set mai present nhi hai aur ap ko error nhi chaihey toh ap discard ko use karo
s = {1,2,3,4,5,6}
s.discard(10)
print(s)

#5).pop()  #remove the smallest  element of set
s = {1,2,3,4,5,6}
s.pop()
print(s)

#6).clear()  #remove all the element and gives us an empty set
s = {1,2,3,4,5,6}
s.clear()
print(s)



"""


#1. intersection
#2. union
#3. difference
#4. symmetric difference



"""
s1 = {1,2,3,4}
s2 = {2,3,4,6}
print(f"intersection : {s1.intersection(s2)}")
print(f"union: {s1.union(s2)}")
print(f"difference :{s1.difference(s2)}")
print(f"symmetric difference :{s1.symmetric_difference(s2)}")


#new method in set  :-  frozenset
# #isme na kuch add hota hai na kuch remove
#frozenset is a function
fs = { 10,20,30,40,50}
frozenset(fs)
fs.add(60)
fs.remove(10)
print(fs)

"""