#DAY 6
()
#WAP to compress a string by replacing consecutive character with their counts
#sample ouput="aaabbbccc"
#ouput="a3b3c4"
# str1 = "aaabbbcccc"
# str2 = ""
# count = 1
# for i in range(len(str1)-1):
#     if str1[i] == str1[i+1]:
#         count += 1
#     else:
#         str2 = str2 + str1[i] + str(count)
#         count = 1
# str2 = str2 + str1[-1] + str(count)
# print(str2)


#WAP to reverse esch word in a string
#sample output="Hello world"
# str="Hello World"
# b=str.split()
# for i in b:
#     print(i[::-1],end=" ")

()
#Abstract---------------------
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


# from abc import ABC, abstractmethod   
# class Irctc(ABC):#abstract class  
  
#     @abstractmethod  
#     def bookTicket(self): # abstract method  
#         pass  
  
# class MakeMyTrip(Irctc):  
  
#     def bookTicket(self):  
#         print( "  ==========================================")  
#         print("    Welcome To makemytrip   ")  
#         source      = input("Enter a source station name")  
#         destination = input("Enter destination name")  
#         date        = input("Enter date")  
#         print( "  ==========================================")  
          
# class GoIbibo(Irctc):  
      
#     def bookTicket(self):  
#         print("    Welcome To GOIBIBO")  
#         source      = input("Enter a source station name")  
#         destination = input("Enter destination name")  
#         date        = input("Enter date")  
  
# class Yatra(Irctc):  
      
#     def bookTicket(self):  
#         print("    Welcome To Yatra  ")  
#         source      = input("Enter a source station name")  
#         destination = input("Enter destination name")  
#         date        = input("Enter date")  
  
# m = MakeMyTrip()  
# m.bookTicket()  
# g = GoIbibo()  
# g.bookTicket()  
# y = Yatra()  
# y.bookTicket()

     
#Encapsulation ---------------------------
# private
# public     
# class Base:  #parent class
#     def __init__(self):
#         print("Parent class constructor called")
#         self.a="sneha"    #public data member
#         self.__c="prasad"  #private member
# #creating derived class/child class        
# class Derived(Base):
#     def __init__(self):
#         #calling constructor of Base class
#         Base.__init__(self)
#         # print("calling private member of base class:")
#         # print(self.a)
#         # print(self.__c)        
# # obj1=Derived()
# # print(obj1.a)
# # print(obj1.__c)
# obj2=Base()
# print(obj2.a)  #Accessible
# print(obj2.__c)  #not Accessible


# class Rbi:
#     #Declaring public method
#     def PublicPolicy(self):
#         print("check the public policy of RBI:")

# #declaring private method
#     def __PrivatePolicy(self):
#         print("there is some private policy whch is not accessible for public")
# class Sbi(Rbi): 
#     def __init__(self):#first Sbi class comst called
#         Rbi.__init__(self)  #second parent class costr called

#     def callingPublicMethod(self): #child class public method
#         print("\nInside child class") 
#         self.PublicPolicy() #calling parent class public method

#     def callingPrivatePolicyMethod(self): #child class public method
#         self.__PrivatePolicy()  #calling parent class private method

# obj1=Sbi()
# obj1.callingPublicMethod()
# obj1.callingPrivateMethod()
# obj1.PublicPolicy()
# obj1.__PrivatePolicy()
# obj2=Rbi()
# obj2.PublicPolicy()
# obj2.__PrivatePolicy()
# obj2=Rbi()
# obj2.PublicPolicy()
# obj2._Rbi__PrivatePolicy()


#Wipro Question
# n = int(input("Enter size of list: "))
# number = []
# for i in range(n):
#     val1 = int(input("enter values: "))
#     number.append(val1)
# x = []
# y = []
# for i in number:
#     if i %2 == 0:
#         x.append(i)
#     else:
#         y.append(i)
# print(x + y)



#Data struture--------------------------------------------
#Stack---------
#1.stack implementation without size limit
# import sys
# class Stack:
#     def __init__(self):
#         self.stacklist=[]  #stack created

#     def push(self,value):
#         self.stacklist.append(value)

#     def displayStack(self):
#         print("----------------------")
#         print(self.stacklist)
#         print("----------------------")

#     def isEmpty(self):
#         if self.stacklist==[]:
#             return True
#         else:
#             return False
        
#     def pop(self):
#         if self.isEmpty():
#             print("stack is empty:")
#         else:
#             return self.stacklist.pop() 

#     def deleteStack(self):
#         self.staclist=None    
#         return "Stack is deleted"   

#     def peek(self):
#         if self.isEmpty():
#             return "Stack is Empty" 
#         else:
#             return self.stcklist[-1]  
            
# stackobj=Stack()   #stack object has created     

# while True:
     
#     print("1.Push Element in Stack:")
#     print("2.Display stack elements:")
#     print("3.isEmpty:")
#     print("4.pop element")
#     print("5.Delete stack:")
#     print("6 peak operation")
#     print("7.exit")

#     choice=int(input("Enter your choice:"))
#     if choice==1:
#         val=int(input("Enter value for stack:"))
#         stackobj.push(val)
#     elif choice==2:
#         stackobj.displayStack()    
#     elif choice==3:
#         print(stackobj.isEmpty())  
#     elif choice==4:
#         print(stackobj.pop())    
#     elif choice==5:
#         print(stackobj.deleteStack())
#     elif choice==6:
#         print(stackobj.peek())
#     elif choice==7:
#         sys.exit()    
       

  #stack with size     
# import sys
# class Stack:
#     def __init__(self,stacksize):
#         self.stacklist=[]
#         self.stacksize=stacksize#stack created
    
#     def isFull(self):
#         if len(self.stacklist)==self.stacksize:
#             return True
#         else:
#             return False
    
#     def push(self,value):
#         if self.isFull():
#             print("stack is full")
#         else:
#             self.stacklist.append(value)
    
    
#     def displayStack(self):
#         print("---------------------")
#         print(self.stacklist)
#         print("----------------------")
    
#     def isEmpty(self):
#         if self.stacklist==[]:
#             return True
#         else:
#             return False
        
#     def pop(self):
#         if self.isEmpty():
#             print("stack is empty:")
#         else:
#             return self.stacklist.pop()
    
#     def deleteStack(self):
#         self.stacklist=None
#         return"stack is deleted"
        
#     def peek(self):
#         if self.isEmpty():
#             return "stack is empty"
#         else:
#             return self.stacklist[-1]
        
# size=int(input("enter the size of stack:"))
# stackobj=Stack(size)


# stackobj=Stack(size)
# while True:
    
#     print("1.push element in stack:")
#     print("2.Display stack element:")
#     print("3.stack is empty:")
#     print("4.pop operation:")
#     print("5.delete stack:")
#     print("6.peek operation:")
#     print("7.Exit")

#     choice=int(input("enter your choice:"))
    
#     if choice==1:
#         val=int(input("enter value for stack:"))
#         stackobj.push(val)
    
#     elif choice==2:
#         stackobj.displayStack()
#     elif choice==3:
#         print(stackobj.isEmpty())
#     elif choice==4:
#         print(stackobj.pop())
#     elif choice==5:
#         print(stackobj.deleteStack())
#     elif choice==6:
#         print(stackobj.peek())
#     elif choice==7:
#         sys.exit()     



#tower of hanoi
# import time

# class Tower:
#     def __init__(self):
#         self.A = [3, 2, 1]
#         self.B = []
#         self.C = []

#     def display(self, msg):
#         print("A=", self.A, "   B=", self.B, "   C=", self.C)
#         print(msg)
#         print("===================================")
#         time.sleep(1)

#     def pass1(self):
#         temp = self.A.pop()
#         self.C.append(temp)
#         self.display("Pass One Completed")

#     def pass2(self):
#         temp = self.A.pop()
#         self.B.append(temp)
#         self.display("Pass Two Completed")

#     def pass3(self):
#         temp = self.C.pop()
#         self.B.append(temp)
#         self.display("Pass Three Completed")

#     def pass4(self):
#         temp = self.A.pop()
#         self.C.append(temp)
#         self.display("Pass Four Completed")

#     def pass5(self):
#         temp = self.B.pop()
#         self.A.append(temp)
#         self.display("Pass Five Completed")

#     def pass6(self):
#         temp = self.B.pop()
#         self.C.append(temp)
#         self.display("Pass Six Completed")

#     def pass7(self):
#         temp = self.A.pop()
#         self.C.append(temp)
#         self.display("Pass Seven Completed")


# # 🔥 Run Program
# obj = Tower()

# print("Initial State:")
# obj.display("Start")

# obj.pass1()
# obj.pass2()
# obj.pass3()
# obj.pass4()
# obj.pass5()
# obj.pass6()
# obj.pass7()

# print("Final State:")
# obj.display("End")