#oops
#syntax
'''class classname():
    #attributes
    name="arshi"
    age = 21
    place = "vja"
    def fname(method_name):
        print(statement..)
a=classname()
a.fname()'''

#class declaration
'''class Details():
    name="Arshi"
    age=21
    place = "vja"
    def display(self):
        print(self.name,self.age,self.place)
a=Details()
print(dir(a))
a.display() 
'''


#object instantiation
'''class Details():
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=Details()
b = Details()
print(dir(a))
a.data("Arshi",21,"vja")

a.display()
a.data("Asmi",22,"vja")
a.display()'''



#object initialization
#__init__
'''class Details():
    #creating a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place = place
    def display(self):
        print(self.name,self.age,self.place)
a=Details("Arshi",21,"vja")
print(dir(a))
a.display()
'''


'''class Details():
    #creating a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place = place
    def display(self):
        print(self.name,self.age,self.place)
a=Details(input("Enter name"),int(input("Enter age")),input("Enter place"))
print(dir(a))
a.display()'''


'''class Details():
    #creating a constructor
    def __init__(self):
        self.name=input()
        self.age=int(input())
        self.place = input()
    def display(self):
        print(self.name,self.age,self.place)
a=Details()
print(dir(a))
a.display()'''


#difference b/w _ and ___

'''class Employee1():
    def __init__(self):
        self.name="Arshi"
        self._mailid = "arshi@gmail.com"
        self.__salary  = 40000 #private variable
class Employee2():
    def __init__(self):
        self.name="Asmi"
        self._mailid = "asmi@gmail.com"
        self.__salary  = 80000

a=Employee1()
b = Employee2()
print(dir(a))
print(a.name)
print(a._mailid)
#print(a.__salary)
print(a._Employee1__salary)
print(dir(b))
print(b.name)
print(b._mailid)
print(b._Employee2__salary)'''





#operator Overloading
'''a=3;b=5
print(a+b)
print(a.__add__(b))
print(a.__add__(8))
print(a.__sub__(b))
print(b.__mul__(5))
#print(a.__div__(b))
print(a.__pow__(b))
print(a.__ge__(10))
print(b.__le__(20))

a=[1,2,3,4,5];b=[5,6,7,8,9]
print(a.__add__(b))
print(a.__getitem__(3))
print(b.__getitem__(4))

a="code";b="gnan"
print(a.__add__(b))
a="arshi";b="thota"
print(a.__add__(" "+b).title())
print("Arshi".__add__("tha"))'''


#operator overridding
class A():
    def __init__(self,a):
        self.a = a
    def __add__(self,value):
        return self.a*value.b
class B():
    def __init__(self,b):
        self.b = b
x=A(10)
y=B(10)
print(x+y)













        

