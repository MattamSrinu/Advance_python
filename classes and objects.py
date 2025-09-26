#Class: Person
#Create a class Person with attributes name and age.
#Add a method greet() that prints "Hello, my name is <name> and I am <age> years old."
#Create two Person objects and call their greet() method.class person:
#::::::::::::program::::::::::::
class person:
    def __init__(self,Name,Age):
            self.name=Name
            self.age=Age
    def greet(self):
        print(f"my name is {self.name} and i am{self.age} years old")
person1=person("M.Srinu",24)
person2=person("M.Ramu",21)
person1.greet()
person2.greet()

#Class: Rectangle
#Define a class Rectangle with attributes length and width.
#Add methods to calculate:
#Area: length * width
#Perimeter: 2 * (length + width)
#Create a rectangle object and display area and perimeter.
#::::::::::::::program::::::::::::
class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def Area(self):
        print("The area is:",self.length*self.width)
    def perimeter(self):
        print("The perimeter is:",2*(self.length+self.width))
obj=Rectangle(25,36)
obj.Area()
obj.perimeter()

#Class: Student
#Create a class Student with attributes name, roll_number, and marks (out of 100).
#Add a method has_passed() that returns True if marks are 40 or above.
#Create a student object and check if they have passed.
#::::::::Program:::::::
while True:
    class student:
        def __init__(self,name,rollnumber,marks):
            self.name=name
            self.rollnumber=rollnumber
            self.marks=marks
        def has_passed(self):
            if self.marks>=40:
                print("passed")
            else:
                print("failed")
    stu_name=input("enter your name:")
    stu_id=int(input("enter your roll number:"))
    stu_marks=int(input("enter your marks:"))
    obj=student(stu_name,stu_id,stu_marks)
    obj.has_passed()
    choice=input("Do you want to continue(yes/no):")
    if choice.lower()!="yes":
        print("Thank you for visiting")
        break



class Dog:
    attr1="mammal"
    def __init__(self,name):
        self.name=name
Rodger=Dog("Rodger")
Tommy=Dog("Tommy")
print("Rodger is a {}".format(Rodger.__class__.attr1))
print("Tommy is also a {}".format(Tommy.__class__.attr1))
print("my name is {}".format(Rodger.name))
print("my name is {}".format(Tommy.name))

class car:
    def _init_(self, input_color, input_veh_num, input_eng_num,input_model_num):
        self.input_color=input_color
        self.vehiclenum=input_veh_num
        self.engnum=input_eng_num
        self.modelnum=input_model_num

    def describe(s1):
        print(s1.color, s1.veh_num)

    def drive(self):
        print("car in driving mode")

car1=car("red",123,345,456)
car2=car("blue",124,345,456)
car3=car("black",125,345,456)
car4=car("yellow",145,235,635)

#Different Types Methods in Oops -----------------------------------------------------------DECORATORS--------------------------------------------------------------------------------------------------------
#1.Instance
#2.Class
#3.Static
def example_decorator(func):
    def wrapper():                                 
        print('Check A4 sheets and Ink')      
        func()                                            
        print('Task completed. Thank you')
        return yield                         
def printer():
    print('I am printing')
printer()

#======================================print(class.mro())==============================================
print(childclass.mro())


#============================m.overloading=============================================
class bank:
    def __init__(self,accnum,balan):
        self.accnum=accnum
        self.balan=balan
    def __add__(self,other):
        return self.balan+other.balan

ba1=bank("123",356)
ba2=bank("234",-32)
print(ba1+ba2)     //(+) is defines the function .__add__ and it calls in the class after it is giving the values
 
#same like as when we used the (mul,sub,division) it defoines the function (.__mul__,.__sub__,.__div__) so in this way we used the method overloading.

                                                             #ENCAPSULATION EXAMPLES 
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance  # private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient funds")

    def get_balance(self):
        return self.__balance

# Create account
account = BankAccount("Alice", 1000)
account.deposit(500)
print(account.get_balance())  # Output: 1500
account.withdraw(200)
print(account.get_balance())  # Output: 1300
# Try to access private variable directly
print(account.__balance) 

                                                                  #EXAMPPLE 2
                 
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks  # Private attribute

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks! Must be between 0 and 100.")

    def get_marks(self):
        return self.__marks

# Using the class
student = Student("John", 85)
print(student.get_marks())   # Output: 85
student.set_marks(95)        # Valid update
print(student.get_marks())   # Output: 95
student.set_marks(120)       # Invalid update
print(student.get_marks())   # Still 95
# Trying to access private data directly
print(student.__marks)  


                                                       #INHERITANCE EXAMPLE
class Animal:
    def make_sound(self):
        pass
class Dog(Animal):
    def method1(self):
        return "Bow"
class Cat(Dog):
    def method2(self):
        return "meow"
obj=Cat()
print(obj.method2())
print(obj.method1())

                                                                #OVER RIDING
class Animal:
    def speak(self):
        print("The animal makes a sound")
class Dog(Animal):
    def speak(self):
        print("The dog barks")
# Create objects
a = Animal()
d = Dog()
a.speak()   # Output: The animal makes a sound
d.speak()   # Output: The dog barks

                                                          #METHOD OVERLOADING
class Demo:
    def show(self, a=None, b=None):
        if a is not None and b is not None:
            print("Two arguments:", a, b)
        elif a is not None:
            print("One argument:", a)
        else:
            print("No arguments")

d = Demo()
d.show()           # Output: No arguments
d.show(10)         # Output: One argument: 10
d.show(10, 20)     # Output: Two arguments: 10 20
    
                                                                       #POLYMORPHISM WITH @ EXAMPLES
class Animal:
    def speak(self):
        pass
    class Dog(Animal):
        def speak(self):
            return "Woof!"
    class Cat(Animal):
        def speak(self):
            return "Meow!"
# Polymorphism in action
def make_animal_speak(animal):
    print(animal.speak())
# Using different subclasses
dog = Dog()
cat = Cat()
make_animal_speak(dog)  # Output: Woof!
make_animal_speak(cat)  # Output: Meow!

                                                                                   #Example 2

import math

# Base class
class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implement abstract method")

# Rectangle subclass
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

# Circle subclass
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

# Function that uses polymorphism
def print_area(shape):
    print(f"The area is: {shape.area():.2f}")

# Create objects
rect = Rectangle(5, 3)
circ = Circle(4)

# Polymorphism in action
print_area(rect)   # The area is: 15.00
print_area(circ)   # The area is: 50.27
















    

