# l=[1,2,3]
# print(len(l))

# l=["ravi","raju",12]
# print(len(l))

#Functions two types 
# 1. User defined functions
# 2. Built-in functions

# UDF
# UDF have 4 types

# *without parameter and without return value
# *without parameter and with return value
# *with parameter and without return value
# *with parameter and with return value

# 1:
def message():
     print("hello world")
message()
print(10,20,30)
message()
print("hello world")

# 2:
def add():
    a=20
    b=78
    print(a+b)
add()
add()

# 3:
def add(a,b):
    print(a+b)
add (10,20)
add(100,200)
add(30,29)
add(12,45)

# 4:
#types:
# 1.without return value and without parameter

def student():
    name="ravi"
    roln=123
    print(name,"",roln)
student()

def student():
    name="raju","rani"
    roln=99,89
    print(name," ",roln)
student()

# 2.with parameter and without return type

def student(name,roln,subject,marks):
    print(name,roln,subject,marks)
student("raju",1,"telugu",99)
student("rani",2,"telugu",89)
student("janu",3,"telugu",78)
student("puja",4,"telugu",78)
student("sita",5,"telugu",78)

# 3.without parameter and with return type

def jasmin():
    return ("leet code")
print(jasmin())

def add():
    return(10+20)
print(add())

def main():
    return("python is main")
print(main())

def job():
    return("you want job you have a good siklls")
print(job())

#4.with parameter and with return type

def add(a,b):
    c=a+b
    print(add(10,40))
    print(add(30,40))
    print(add(10,50))
    print(add(1,40))
    print(add(45,40))

def login(usernamr,password):
    d={"raju",12,"ramya",798,"rani",58}
    print("back end print")
username=input("enter a name=")
password=int(input("enter a password"))
if(username in d keys()and password in d values()):
    print("login succ")
else:
    print("check your cred")
    print("front a name=")
    u=input("enter a name")
    p=int(input(enter pass="))

# Arguments:

def add(a,b):
    pass
add (10,20)

# 1.positional arguments:

# with parameter without return type:

def login(username,password):
    if(username=="ravi" and password=="1234"):
        print("login success")
    else:
        print("check your details")
    login("ravi","1234")

# key word arguments:

def student(username,password):
    print(username,password)
student("ravi","123")






