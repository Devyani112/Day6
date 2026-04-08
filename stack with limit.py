# #Stack implementation with size limit
# import sys
# class Stack:
#     def __init__(self,stackSize):     #parameterize constructor
#         self.stackList=[]
#         self.stackSize = stackSize   # ✅ corrected

#     def isFull(self):
#         if len(self.stackList) ==self.stackSize:
#             return True
#         else:
#             return False

#     def push(self,value):
#         if self.isFull():
#             print("Stack is Full")
#         else:
#             self.stackList.append(value)
        
#     def displayStack(self):
#         print("---------------")
#         print(self.stackList)
#         print("----------------")

#     def isEmpty(self):

#         if self.stackList ==[]:
#             return True
#         else:
#             return False  
#     def pop(self):
#         if self.isEmpty():
#             return "Stack is empty"
#         else:
#             return self.stackList.pop()
#     def deleteStack(self):
#         self.stackList =None 
#         return "Stack is deleted" 
#     def peek(self):
#         if self.isEmpty():
#             return "Stack is empty:"
#         else:
#             return self.stackList[-1] 


# # ✅ moved outside class
# size = int(input("Enter the size of stack:"))
# stackObj = Stack(size)    

# while True:
   
#     print("1. Push Element in Stack:")
#     print("2.Display Stack Element:")
#     print("3.Check isempty:")
#     print("4.Pop operation:")
#     print("5.Delete Stack:")
#     print("6.Peek operation:")
#     print("7.Exit")

#     choice = int(input("Enter Your choice:"))
#     if choice ==1:
#         val = int(input("Enter the value for stack:"))
#         stackObj.push(val)
#     elif choice ==2:
#         stackObj.displayStack() 
#     elif choice ==3:
#         print(stackObj.isEmpty())   
#     elif choice ==4:
#         print(stackObj.pop())
#     elif choice ==5:
#         print(stackObj.deleteStack()) 
#     elif choice ==6:
#         print(stackObj.peek())  
#     elif choice ==7:
#          sys.exit()   