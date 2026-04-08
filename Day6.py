# # write a program to reverse each word in a string
# s = "Hello World"
# words = s.split()
# result = ""
# for word in words:
#     result += word[::-1] + " "
# print(result)

# # Write a program to compress a string by replacing consecutive characters with their counts
# s = "aaabbc"
# res = ""
# c = 1
# for i in range(len(s)):
#     if i == len(s)-1 or s[i] != s[i+1]:
#         res += s[i] + str(c)
#         c = 1
#     else:
#         c += c+1
# print(res)
#=========================================================================

#abstrction:

# # python does not support abstaction 
# from abc import ABC, abstractmethod  
# class Help4code(ABC): # abstract class  
#     @abstractmethod # decorator  
#     def training(self):# abstract method  
#         pass  
       
#     @abstractmethod   # abstract method  
#     def placement(self):  
#         pass  
  
# class Ashish(Help4code):  
#     def training(self):  
#         print('C , C++ , Java')  
#     def placement(self):  
#         print("Java placement")  
  
# class Ankush(Help4code):  
#     def training(self):  
#         print("Python | Django")  
#     def placement(self):  
#         print("Python placement students")  
  
# class Prashant(Help4code):  
#     def training(self):  
#         print("Machine learning")  
#     def placement(self):  
#         print("Data science placement")  
  
# obj1 = Ashish()  
# obj1.training()  
# obj1.placement()  
  
# obj2 = Ankush()  
# obj2.training()  
# obj2.placement()  
  
# obj3 = Prashant()  
# obj3.training()  
# obj3.placement()                                     


#==============================================================
# from abc import ABC, abstractmethod
# class Irctc(ABC):
#     @abstractmethod
#     def bookTicket(self):
#         pass
# class MakeMyTrip(Irctc):
#     def bookTicket(self):
#         print ("---------------")
#         print("  Welcome to makemytrip.com")
#         source = input("Enter a source station name:")
#         destination= input("Enter a destination name:")
#         data= input("Enter data:")
# class GoIbibo(Irctc):
#     def bookTicket(self):
#         print("Welcome To GoIbibo.com")
#         print("------------")
#         source = input("Enter a source station:")
#         destination = input("Enter a destination name:")
#         data=input("Enter data:")
# class Yatra(Irctc):       
#     def bookTicket(self):
#         print("Welcome To Yatra.com")
#         print("---------------")
#         source = input("Enter a source station:")
#         destination = input("Enter a destination name:")
#         data=input("Enter data:")
# m = MakeMyTrip()  
# m.bookTicket()  
# g = GoIbibo()  
# g.bookTicket()  
# y = Yatra()  
# y.bookTicket()           



#=========================================================================
# class Base:
#     def __init__(self):
#         print("Parent class constructor called")
#         self.a ="sanika" #public data member 
#         self.__c="devyani" #private member
# #craeting a derived class/childe class                 
# class Derived(Base):
#     def __init__(self):
#         Base.__init__(self)
#         # print("Calling private member of base class:")
#         # print(self.a)
#         # print(self.__c)
# # obj1=Derived()
# # print(obj1.a)
# # print(obj1.__c)      
# obj2=Base()
# print(obj2.a)#accessible
# print(obj2.__c)#not accessible


#=================================================
# class Rbi:
#     def publicPolicy(self):
#         print("Chcek the public policy of RBI")

#     #Declaring private method
#     def __privatePolicy(self):
#         print("There is some private policy which is not accessible for public")

# class Sbi(Rbi):
#     def __init__(self):
#         Rbi.__init__(self)

#     def callingPublicMethod(self):
#         print("\nInside child class")
#         self.publicPolicy()
#     def callingPrivateMethod(self):
#         self.__PrivatePolicy()
# # obj1=Sbi()
# # obj1.callingPublicMethod()
# # obj1.callingPrivateMethod()
# # obj1.publicPolicy()
# # obj1.__privatePolicy()
# obj2=Rbi()
# obj2.publicPolicy()
# obj2.__privatePolicy()
# # obj2=Rbi()
# # obj2.publicPolicy()
# # obj2.Rbi__privatePolicy()



# # Read input
# n = int(input("Enter number of elements: "))
# arr = list(map(int, input("Enter elements: ").split()))
# # Separate even and odd numbers
# even = []
# odd = []
# for num in arr:
#     if num % 2 == 0:
#         even.append(num)
#     else:
#         odd.append(num)
# # Combine even + odd
# result = even + odd
# # Print output
# print("Output:")
# print(*result)


#=================================================
#Stack:


# stack implementation without size limit and with size limit
# STack
# import sys   

# class Stack:
#     def __init__(self):
#         self.stackList = []

#     def push(self, value):
#         self.stackList.append(value)

#     def displayStack(self):
#         print("--------")
#         print(self.stackList)
#         print("---------------")

#     def isEmpty(self):
#         return self.stackList == []

#     def pop(self):
#         if self.isEmpty():
#             return "Stack is Empty"
#         else:
#             return self.stackList.pop() 

#     def deleteStack(self):
#         self.stackList = None
#         return "Stack is deleted"

#     def peek(self):
#         if self.isEmpty():
#             return "Stack is Empty"
#         else:
#             return self.stackList[-1]      

# stackObj = Stack()        

# while True:
#     print("1.Push Element in Stack")
#     print("2.Display Stack Element")
#     print("3.Check is empty")
#     print("4.Pop operation")
#     print("5.Delete operation")
#     print("6.Peek operation")
#     print("7.Exit")

#     choice = int(input("Enter Your choice: "))

#     if choice == 1:
#         val = int(input("Enter the value for stack: "))
#         stackObj.push(val)

#     elif choice == 2:
#         stackObj.displayStack()

#     elif choice == 3:
#         print(stackObj.isEmpty())

#     elif choice == 4:
#         print(stackObj.pop())

#     elif choice == 5:
#         print(stackObj.deleteStack())

#     elif choice == 6:
#         print(stackObj.peek())   

#     elif choice == 7:
#         print("Exiting program...")
#         sys.exit()  


#==========================================================================
# import time

# class Hanoi:
#     def __init__(self):
#         self.A = [3, 2, 1]
#         self.B = []
#         self.C = []

#     def display(self):
#         print("A=", self.A, "    ", "B=", self.B, "   ", "C=", self.C)
#         print("--------------------------------------------------")

#     def pass1(self):
#         self.temp = self.A.pop()
#         self.B.append(self.temp)
#         time.sleep(1)
#         print("Pass One Completed======================")
#         self.display()

#     def pass2(self):
#         self.temp = self.A.pop()
#         self.C.append(self.temp)
#         time.sleep(1)
#         print("Pass Two Completed======================")
#         self.display()

#     def pass3(self):
#         self.temp = self.B.pop()
#         self.C.append(self.temp)
#         time.sleep(1)
#         print("Pass Three Completed======================")
#         self.display()

#     def pass4(self):
#         self.temp = self.A.pop()
#         self.B.append(self.temp)
#         time.sleep(1)
#         print("Pass Four Completed======================")
#         self.display()

#     def pass5(self):
#         self.temp = self.C.pop()
#         self.A.append(self.temp)
#         time.sleep(1)
#         print("Pass Five Completed======================")
#         self.display()

#     def pass6(self):
#         self.temp = self.C.pop()
#         self.B.append(self.temp)
#         time.sleep(1)
#         print("Pass Six Completed======================")
#         self.display()

    
#     def pass7(self):
#         self.temp = self.A.pop()
#         self.C.append(self.temp)
#         time.sleep(1)
#         print("Pass Seven Completed======================")
#         self.display()


# # Driver code
# obj = Hanoi()

# print("Initial State:")
# obj.display()

# obj.pass1()
# obj.pass2()
# obj.pass3()
# obj.pass4()
# obj.pass5()
# obj.pass6()
# obj.pass7()