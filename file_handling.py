#vineet 's friend notes


#file handling
# file = open('sets.py')
# print(file.read())
# file.close()

#file handling
"""
modes
'r' - read (default)
'w' - write
'a' - append
'x' - create and write
'r+' - read and write
'w+' - write and read
'a+' - append and read
"""
#1.'w' write
# file = open("rooti.txt",'w')
# file.write("rooti kha lo gyesh or sabji bhi hai")
# file.close()


#2.'a' append
# file = open("rooti.txt",'a')
# file.write("rooti kha lo gyesh or sabji bhi hai")
# file.close()

#3. 
# file = open("rooti.txt",'w')
# for i in file:
#     print(i)
# file.close()

#write statement
# with open('rooti.txt','w') as file:
#     file.write('contant overwritten')
#     print('DONE')


#paths
# from os import path
# from pathlib import Path
# p = Path("rooti.txt")
# if p.exists():
#     print("file exists")
# else:   
#     print("file does not exist")



#nandini notes

# File Handling 
# file = open('list.py')
# print(file.read())
# file.choose()

# """
# Modes 
# """
# w - write mode (Arar file created nahi hai toh create ho jayegi, agar purna data hai toh overwrite ho jayega.)
# a - append mode
# r - read mode
# x - create mode
# """

# file = open('Gangadhar.txt','w')
# file.write('This is Gangadhar file')
# file.close()

# file = open('Gangadhar.txt','w')
# file.write('This content is now overwritten')
# file.close()

# file = open('Gangadhar.txt','w')
# file.write('the content is added using a (append) mode')
# file.close()

# file = open('Gangadhar.txt','r')
# for i in file:
#     print(i)
# file.close()

#With statement
# with open('Gangadhar.txt','r')as file:
#      print(file.read())

# with open('Gangadhar.txt','w')as file:
#     file.write('content overwritten')
#     print('Done')

#Paths
# C:\Users\tanis\Desktop\New Folder\Saktiman.txt
# from pathlib import Path
# p = Path('Saktiman.txt') 
# if p.exists():
#      print('file exists')
# else:
#      print('file does not exist')





#tanishq sir notes

#File Handling
"""
Modes 
----
w - write mode (1. Agar file created nahi hai tohb create ho jayegi, 2. Agar purana data hai toh overwrite ho jayega.)
a - append mode
r - read mode
x - create mode
"""


"""
file = open('Gangadhar.txt','r')
for i in file:
    print(i)
file.close()
"""

#with statement (Auto Close)
"""
with open('Gangadhar.txt','r') as file:
    print(file.read())

with open('Gangadhar.txt','w') as file:
    file.write('Content overwritten')
    print('DONE')
"""


#Paths
# C:\Users\tanis\Desktop\New folder\Shaktiman.txt
"""
from pathlib import Path
p = Path('Shaktiman.txt')
if p.exists():
    print('File exists')
else:
    print('File does not exist')
"""