"""n = int(input("please tell your number : ")) # 5


sum = 0
for i in range(1,n+1):
    sum = sum + i


print(sum)"""



"""n = int(input("which number factorial you want :- "))

fact = 1

for i in range(1,n+1):
    fact = fact * i

print(fact)"""


"""n = int(input("tell your number :- "))
evensum = 0 
oddsum = 0 
for i in range(1,n+1):
    if i % 2 == 0:
        evensum = evensum + i
    else:
        oddsum = oddsum + i

print(f"even sum is {evensum} and odd sum is {oddsum}")"""



"""n = int(input("which number factors you want :- "))
for i in range(1,n+1):
    if n % i == 0:
        print(i)"""


"""n= int(input("which number factor you want;-"))
for i in range (1,n+1):
    if n%i ==0:for
         print(i)"""
""" n=int (input ("which number factor you want:=") )
count =0

for i in range (1,n+1):
 if n%i == 0:
          count = count+1
if count ==2:
    print ("my number is prime")   
else :
    print("composite number") """


#condition statements
      

#attendance=65
"""if attendance > 75:
    print("no college")
else :
    print("jao cpllege") """   



 #elif -> elsee +if
""" attendance = 80
if attendance >_85
   print("Never go to college")
elif attendance >- 75
   print ("we will think")
else:
   print("jana padega") """



"""attendance = 65
print("no college" if attendance >=75 else "Go to college")"""


# ternary if else
"""attendance = 95
print ("No college" if attendance >=85 else "can go to college " if attendance >-75 else "go to college")"""



#control flow statements->for,while

"""for i in range (1,10,1):
   print(i)


for i in range ( 1,10,2):
  print(i)



for i in range (0,11,2):
  print(i)"""



"""range(1,11):
    if i % 2 ==0:
       print(f"{i} Even")
    else :
    print (f"{i} odd")"""





"""n = int(input("number batao:-"))  

for i in range(2,(n//2)+1):
   if n % i ==0:
     print ("your number is composite")
     break
   else:
      print("your number is prime")"""



"""a = 10
while a > 0:
    print(a)
    a = a - 1"""

"""a =24356789
while a > 0:
    print (a%10)
    a = a //10"""


"""n= int (input ("tell your number:-"))
while n!=0
  print(n$10)
  n = n//10  """


"""n =int (input("tell your number:-")) 
sum = 0
while n!= 0:
  sum =sum + n%10
  n= n//10   
  print(sum)"""


#raverse a number



"""n = int (input("tell your number:-"))
rev = 0
while n!=0:
    rev = rev * 10 + n % 10
    n =  n//10
print(rev)
"""



"""n =int(input("please tell your number:-"))
copy = n
rev = 0
while n!=0:
  rev = rev*10 + n%10
  n = n//10

if rev == copy:
  print("palindrome")
else:
  print("not a palindrome")"""




#Q1   take a digit input from user and reverse is using for loop

"""n = input ("enter  your Digit")
print(n(::-1))"""



"""n = int(input ('enter your digit'))
digit ="" 
for  i in str(n (::-1)):
   digit  = digit + 1
 print (digit)"""




""" print("helllo world \n*5")  """


#Q3 fibonacci series upto N terms
 
"""n = int(input("Enter your series no:"))
 a = 0 
b = 1
for i in range (n):
 print(a)
a,b=b,a+b"""


#Q3 print the largest digit in a number

"""n = 4289
largest = 0 
for i in str(n):
    a = int(i)
    if a > largest:
        largest  = a
print(largest) """



#Q3 Quessing game
#(User guesses a number until correct)

"""""
import random 

akshay = random.randint(1,50)
for i in range (5):
    tanishq = imt(input ("Enter your number:"))

    if tanishq == akshay:
        print ("you won")
        break
    if tanishq < akshay:
        print("too small go highe")

        if tanish > akshay:
            print ("too high values go for lower")
else:
    print ("Bhaiya ")  """





#Q5 check whether a number is pailindrome or not
"""

num =1231
if str (num) == str(num){::_1}:
  print (f"number (num) is pralindrome")
else
  print (f "number (num) is noy pralindrome")"""

#Q6 keep taking input until user enters 

#Q7 Reverse  a number using while loop
"""n =8934
rev = 0 
while n>0:
    rev  =rev* """


# armstrong number or noy
"""
n = 15 
copy  = n
length  = len(str(n))
sum = 0
while n > 0:
    digit = n % 10
    sum += digit**length
    n = n//10
if copy == sum:
       print("Armstrong number")
else:
    print("Not an armstrong number") 
"""


# user defined function

"""def greeting():   #defining of a function
    print ("hello good morning!!")


greeting( )   #--> calling of a function """




#parameters and argument



"""def addition (a,b): # a snd b are parameters
    print (a + B)


    addition(10,20)"""

"""def palindrome(n):#a and b are Parameters
    rev = 0
    copy = n
    while n!= 0:
        rev = rev * 10 + n%10
        n = n //10

    if copy == rev:
        print ("palindrome")
    else:
        print("not a palindrome ") 

palindrome(121)            
palindrome(134)
palindrome(198891)
palindrome(451)"""


#1st position argument
"""
def mutiply(a,b)#fixed position
    print(a*b)

multiply (12,67)#fixed position  arguments   

#2nd default arguments
def info(a,b,c,d,e):
    print(a,b,c,d,e)

info(12,67,e = 67,c = 12,d = 67
      #if you give a value using default argument you always
     # have to give further values using default arguments"""


#default parameters
"""
def info(name,age,id = None):
   print("info recieved")
info("mahee" ,20)   
"""

#BACKUP CLASS

#Q1.reverse a number 
# Example: 423 -> 324\
""" 
#Aam Zindagi 
num = 423 #324
print(str(num)[::-1])

#mentos Zindagi
num = 423
for i in str(num)[::-1]:
    print(1)"""


#Q2. fibonacci series upto N TERMS
#Example: n = 5->0 1 1 2 3
"""
a = 0 
b = 1 
n = 8 
for i in range(n):
    print(a) # single line mai output chaiyeh toh(a,end="")
    a , b = b , a + b
       """


#Armstrong  Number
"""

n = 153
while  n > 0:
    num = n %10
    print(num)
    n = n//10
    """

"""

n = 153 
copy = n
length = len(str(n))
sum = 0
while n > 0:
    sum = sum +(n%10)**length
    n  = n//10
if copy == sum
    print("Armstrong number")
else:
    print("not a armstrong number ")
    """
"""def hello1():
    hello2()
    print("hello1")

def hello2():
    hello3()
    print("hello2")

def hello3():
    hello4()
    print("hello3")

def hello4():
    print("hello4")

hello1()"""

#return vs print 
"""
def hello():
    return "how are you"

print (hello())"""


"""

def agecheaker(n):
  if n >= 18:
    return True
  else :
    return False

age = int(input("tell your age"))    
if agecheaker( age):
    print("you can vote")
else:
    print("you cannot vote") """

  

"""
def numbers(n):
    if n == 101:
        return "done"
    print(n)
    numbers(n + 1)
numbers(1)
"""



#31) Print string in reverse,its length,in uppercase,lowercase and copy into another string
"""

s = "shery"
print(f"reverse string -> {s[::-1]}")
print(f"Length of string -> {len(s)}")
print(f"String in upper format -> {s.upper()}")
print(f"string in upper format -> {s.lower()}")


"""
#jb hum 2 string ko add kar thay hai string concatination

"""
s = "ShEry"
lower = "" 
upper = "" 
for i in s:
    if i.islower():
        lower = lower + i
    else:
        upper = upper + i
print(lower + upper)  """




"""str1 = "pfe#@%&ksjg0793" 
alpha = 0
digit = 0
special = 0
for i in str1:
    if i.isalpha():
        alpha = alpha + 1
    elif i.isdigit():
        digit = digit + 1
    else:
        special = special + 1
print(f"Alphabet count:{alpha}")
print(f"Digit count:{digit}")
print(f"special count:{special}")   """





#34)compare two strings without using inbuilt functions
"""
str1 = "hello"
str2 = "hello"
if len(str1) == len(str2):
    for i in range(len(str1)):
        if str1[i] != str2[i]:
          print ("string are not same")
          break
        else:
            print("strings are same")
    else:
        print("Both string are of not he same length")        """



#35) Count vowels from given string
"""
str1 = "Hello"
vowels ="aeiouAEIOU"
count = 0

for i in str1:
    if i in vowels:
        count += 1
print(count)      """

"""
def countVowwels():
    str1 = "Hello"
    vowels = "aeiouAEIOU"
    count = 0

    for i in  vowels 
    """
"""

#36) Reverse a string

s = "hello"
rev = ""
for i in s[::-1]:
    rev = rev + i
print(rev)


#37) check string is pallindrome or not

#pallindrome ko aange se yah phir pacha se read karo same hi aata hai (ex-mam)
def pallindrome(s):
s = "Madam"
rev = ""
copy = rev
for i in s[::-1]:
    rev = rev + i
if rev == copy:
    print(f"{s} is an pallindrome")
else:
    print(f"{s} is not a pallindrome")   
    """
"""

#count number of vowels and consonants from a string

s = "mahee"
vowels = 0
consonant  = 0
for i in s:
    if i in "aeiouAIOUE":
        vowels += 1
    else:
        consonant += 1
print(f"total vowels are: {vowels}")
print(f"total consonant are: {consonant}") """



#count the number of digits in a number
"""
n = 1234
count = 0
while n > 0 :
    digits = n % 10
    count = count + 1
    n = n // 10
print (f'count of digit is {count}')    """


#  agar aapke function return statment kahi bhi agaya toh aapka function jaise  act karega 
#if we use return inside a function
#if will act like a mini variable and untill unless we didnt print the variable the output will not be displayed

#find the sum of digits of a number (eg,123->6)
""""
n = 123
sum = 0
while n > 0:
    digit = n % 10
    sum = sum + digit
    n = n // 10
print (f'sum is{sum}')  """
"""

def sumdigit(n):
    sum = 0
    while n > 0:
        digit = n % 10
        sum = sum + digit
        n = n //10
    return f"sum of a digit is :{sum}"
print(sumdigit(123))    """

"""
#check whether a number is armstrong or not
n = 153
copy = n
sum = 0
while n > 0 :
    digit = n % 10
    power = digit ** 3
    sum = sum + power
    n = n // 10
    if copy == sum:
        print("Armstrong number")
    else:
        print("Not an Armstrong number")    """



