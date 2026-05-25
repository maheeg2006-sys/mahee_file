#How can you create a function that adds up two numbers
"""
def add(a,b,c): #yaha a,b kkya hai parameters
    print(a+b+c)

add(10,20)
"""

"""
Problem is what if hume hi nahi pata ki kitne parameters hone wale hai
solution -> Using args
"""

"""
args  -> *variable_name
variable_name -> chacha,mama,lolo kesa bhi likh skte hai
args values ko accept krte hai in the form tuple

Ex:
def add(*chacha):
    for i in chacha:
        print(i)
add(10,20,30,40,50)
"""

# def polio(name,age,pin,contact):
#     print(name,age,pin,contact)
# polio(name="Ramesh",age=22,pin=1222,contact=0000000,grandfather="Lala") #inhe hum bolte hai Keyword Arguments

"""
kwargs -> Keyword Arguments
denote -> **variable_name -> Ramesh,chacha,doremon,bahubali
kwargs -> accepts krte hai sari values ko in the form of dictionary
parameters woh -> Keys
Arguments woh -> Values

Ex:
def polio(**a):
    for i in a:
        print(f"Parameter -> {i} and Argument -> {a[i]}")
        #i-> dict keys , a[i] -> unn keys ki values

polio(name="Suresh",age=21,school="DPs")
"""







"""
lambda function -> jan ek function ek line mai aa jaye.
lambda -> keyword ek variable ko convert kiya function mai.
a,b: a+b -> agar a and b variable mai kuch value aayegi toh hi a+b chalega werna nahi chalega.
"""

add = lambda a,b: a+b
print(add(10,20))




# Write your code here

def add(lamba):
    square = add(lamba)
    print(square)
