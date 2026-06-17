# #Add , Subtract, ,multiplication , Division (Operators)
# # Num1 = 100
# # Num2 = 20
# # Add = Num1 + Num2
# # Sub = Num1 - Num2
# # Mul = Num1 * Num2
# # Div = Num1 / Num2
# # print("Added numbers is :", Add)
# # print("Subtracted numbers is:", Sub)
# # print("Multiplication of numbers is :",Mul)
# # print("The result of division is :",Div)

# # #Floor division
# # Num3= 200
# # Num4=9
# # Floor_division = Num3//Num4
# # print("The result shows only quotient ::",Floor_division)

# #Modulus % gives only remainder
# Num5= 9
# Num6=2
# Modulus=Num5%Num6
# print("Modulus::",Modulus)

# #Exponential ** gives equivalent power
# Num7=8
# Num8=2
# Exp=Num7**Num8
# print("The exponential is:",Exp)

# #Comparison Operator( ==, != ,< ,>, <= , >=)
# #LOGICAL OPERATOR (Use of more than two comparison operator)
# Check = (Num8 == Num5 and Num5 == Num7 and Num8 == Num7)
# print(Check)
# #not
# Check1 = not(Num8 == 25 and Num7 == 15)
# print(check1)
#Ques 1
#From three variables Num1, Num2 & Num3 , Check Num3 is greatest
num1,num2,num3 = 30,20,10
greatest = (num3>num1 and num3>num2)
print(greatest, end=" \n")

#QUes 2
#Given two variables num1 , num2 and check num1 divisible by 3 and compare if it is equal to num 2 or not.
num4,num5 = 15,18
rem = (num4%3)
print ("The remainder from above divison is:",rem,end=" \n")
Check_divisibility = (rem == 0)
print ("The number is divisible by 3:", Check_divisibility,end=" \n")
Check = (rem == num5)
print ("The remainder is equal to num5:", Check, end=" \n")

#QUes 3
#from three variables num1,num2,num3 & check if either num1,num2 & num3 are equal to 100.
No1=24
No2=44
No3=100
No_Equal=(No1==100 or No2==100 or No3==100)
print ("The three numbers are equal to 100 :",No_Equal)






