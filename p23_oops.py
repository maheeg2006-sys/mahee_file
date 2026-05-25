"""

class SharmaVishnu:
    def sample():
        print('This is sample function')
SharmaVishnu.sample()   




class SharmaVishnu:
    def sample():
        print('This is sample function')
SharmaVishnu.sample()   
SharmaVishnu.sample()




class SharmaVishnu: #Blueprint  of Object
    a = "lolo"#Class ke andar variable -> Attributes

    def sample(): #Class ke andar ke function -> Methods
        print('This is  sample function')

SharmaVishnu.sample()
print(SharmaVishnu.a)






class Animal:
    #Attribute
    name = "Animal"

    #Method
    def greet(self): #Ki jab bhi class ke andar ke function ko object ji ki help se call karoge toh ek PARAMETER set krna hoga.

        print("This is Animal Class")


#Object ka naam same as hota hai as name  of the variable
tau = Animal() #here tau is object.
mama = Animal()
mama.greet()


"""


"""
create a class which will perform 2 task:
1. greet the user - "This is ---- class"
2. adding up two numbers.
"""
"""
class Baggah:
    def greet(self):
        print("Hello from baggah class ")
    
    def add(self):
        a = 10
        b = 10
        print(a+b)

obj = Baggah()
obj.greet()
obj.add()

#object ka naam  same as hota hai as name of the variable       
# yadi aapme ek varible ke ander class ko rakh diya toh woh object hai





class SharmaVishnu:
    def greet(self):
        print('This is a function')
    
    def greet(self):
        print("This is 2nd function")

indrapuri = SharmaVishnu()









#Constructor -> represent by __init__ (Dunder Methods)
#Contrutor sabse pehle execute hone wale functions hai doesn't matter inke upar ya neeche koi function present hai

class SharmaVishnu:
    def __init__(self,name,age):
        self.name = name #Instance Attribute
        self.age = age
        print("This is constructor function.")


    def menu(self):
        print(self.name)
        print(self.age)
        print('Paneer Kulche')
obj = SharmaVishnu("Amit",21)
obj.menu()





#make a class which will take 2 numbers as inpput create
#1. 2 instance attribute 
#2. create a function which will print greatest among them

class Sample:
    def __init__(self,a,b):
        self.a = a
        self.b = b
    
    def greater(self):
        if self.a > self.b:
            print(self.a,'is bada')
        else:
            print(self.b,'is bada')
        
obj = Sample(10,20)
obj.greater()



class Laxit:
    def __init__(self):
        print("This is the Laxit class")

    def greet(self,a,b):
        print(f"The sum of {a} and {b} is {a+b}")
    
    def __init__(self):
        print("This is another constructor function")
    def greet(self,name):
        self.name = name #Instance Attribute
        print(f'hello {self.name}')


obj = Laxit()
obj.greet("Laxit:")


     
    
class Sample:
    a = "Chacha"

    def __init__(self,name,age):
        self.name = name
        self.age = age
        print("This is a constructor....")
        print(self.name)
        print(self.age)

obj = Sample("Amit",18)



#1. classmethod

class Animal:
    name = "Dog"
    def greet(self,new):
        self.name = new
        print("This is a greet method")
        print(self.name)
obj = Animal()
obj.greet("cat")



#object attribute kbhi bhi ek class ka attribut ko change nhi kr skta yadi aapko aisa krna hai toh aapko class ki help lena padega 
# instance(object) can never change your class attribute  
class Animal: 
    name = "dog" #classs attribute
    @classmethod
    def change(self,new): #self ->object
        self.name = new
        print(self.name)

cheetah = Animal()
cheetah.change("cat")
print(Animal.name)        



#2. staticmethod

class SharmaVishnu:

    @staticmethod #independent of object ,mtlb object bane ya na bane ghanta farak nhi pdta
    def menu():
        print("paneer kulche")
        print("paneer tikka")
        print("paneer cheese sandwich")
        print("cold coffee")

new_market = SharmaVishnu()
new_market.menu()  







#INHERITANCE

1. Single Inheritance -> 1 Parent class and 1 Child Class
2. Multiple Inheritance -> 2 parent class and 1 child class
3. Multilevel Inheritance
4. Hierarchial Inheritance
5. Hybrid Inheritance
"""


#1. Single Inheritance
"""class Parent:
    def __init__(self):
        print('This is Parent class constructor')

    def greet(self):
        print('This is Parent class')

class Child(Parent):
    def __init__(self):
        print("This is child class constructor")

    def show(self):
        print('This is Child class')


obj = Child()
obj.greet()
obj.show()
"""

"""class Factory:
    def __init__(self,name,color):
        self.name = name
        self.color = color
    
    def show(self):
        print(f'Bag has {self.name} and {self.color} color')
    
class Bata(Factory):
    def __init__(self,name,color,zip,pockets):
        super().__init__(name,color)
        self.zip = zip
        self.pockets = pockets
    
    def display(self):
        print(f'Bag has {self.name} , {self.color} color , {self.zip} zip and {self.pockets} pockets')
Rahul = Bata('Rahul','Purple',4,10)
Rahul.display()"""

"""

#2. Multiple Inheritane -> 2 Parent, 1 Child
class Father: #Parent1

    def __init__(self):
        print('This is Father class constructor')

    def greet_father(self):
        print('This is Father class')

class Mother: #Parent2
    def __init__(self):
        print('This is Mother class constructor')

    def greet_mother(self):
        print('This is Mother class')


class Child(Mother,Father): #Child
    #If we have to run constructor of Father class first
    
    def __init__(self):
        Father.__init__(self) #Sabse pehle Father class ka constructor will be run
        Mother.__init__(self) #After Father class Mother class constructor will be run

obj = Child()
obj.greet_father()
obj.greet_mother()





"""
"""
#Multilevel  inheritance->one child class becomes parent of another class



#ex:1
class A:#parent class
    def greet(self):
        print("This is class A")


class B(A): #Child class
    def show(self):
        print("This is class B")

class C(B): 
    def details(self):
        print("This is class c")


obj = C()
obj.show()           
obj.greet()
"""


"""
ex:2

class CEO:#super parent
    def __init__(self):
        print("This is CEO class constructor")

class Manager(CEO): #child class.parent
    def __init__(self):
        super().__init__()
        print("This is Manager class constructor")

class Employee(Manager):#child
    def __init__(self):
        super().__init__()               
        print("This is Employee class constructor")


rahul = Employee()

"""



"""
#Hierarchial inheritance

#ex:1

class Parent:
    def greet(self):
        print("This is parent class")


class child1(Parent):
      pass


class child2(Parent):
      pass




obj = child2()    #child1 bhi phele karwa sk thay hai access                                                                                                              
obj.greet()


obj2 = child1()    #child2 bhi phele ya baad mai karwa sk thay hai
obj2.greet()



#ex:2


class Account:
  def __init__(self,name,balance):
    self.name = name
    self.balance = balance

  def details(self):
    print(f'Hello {self.name} you have {self.balance}')

class Saving(Account):
  def __init__(self,name,balance):
    super().__init__(name,balance) #parent class ke kuch attribute add karne ki liya
    print(f'This is saving class constructor {self.name} , {self.balance}')

class Current(Account):
  def __init__(self,name,balance,type):
    super().__init__(name,balance)
    self.type = type
    print(f'This is current class constructor {self.name} , {self.balance} , {self.type}')

obj = Current("Mukesh" , 0 , "Current")

"""






class students:
   def __init__(self,name,age,email,number):
       self.name = name
       self.age = age
       self.email = email
       self.number = number
   def display_details(self):
      print(self.name)
      print(self.age)
      print(self.email)
      print(self.number)

 



class class10Admission(students):
   def __init__(self,name,age,email,number):
      super().__init__(name,age,email,number)

      print("admission successful")

class class12Admission(students):
   def __init__(self,name,age,email,number):
      super().__init__(name,age,email,number)

      if self.age >= 16:
         print("Admission successful in class 12")   
      else:
         print("Admission failed!")

             
print("press 1 for class 10th admission")
print("press 2 for class 12th admission ")

choice = int(input("enter  your choice"))

name = input("tell your name :-")
age = int(input("tell your age:-"))
email = input("tell your email :-")
number= input("tell your number")

if choice == 1:
   students1 = class10Admission (name,age,email,number)
   students1.display_details()



if choice == 2:
   students1 = class12Admission (name,age,email,number)
   students1.display_details()






   

