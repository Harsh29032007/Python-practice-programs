#conditional_statement.py

# Q1: Eligibility checker
age = int(input("Enter your age: "))
if age >= 18:
    # here you can write multiple codes but have the proper indentation
    # indentation: proper spacing in the code to show that these lines are part of the if statement
    print("you can vote")
    print("you can drive")
    print("you can work")
elif age < 18:
    print("you cannot vote")
    print("you cannot drive")
    print("you cannot work")
print("End of code")    

#Q2: Largest of three number
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if a >= b and a >= c:
    print("Largest =", a)
elif b >= a and b >= c:
    print("Largest =", b)
else:
    print("Largest =", c)

#Q3: Grade calculator
score = float(input("Please enter your score: "))
if score >=80:
    print("Congratulations!")
    print("You got a A Grade")
elif score < 80 and score>=60:
    print("Good job!")
    print("You got a B Grade")
elif score <60 and score >=40:
    print("Nice try!") 
    print("You got a C Grade")
elif score <40 and score >=35:
    print("Keep trying!")
    print("You got a D Grade")
else:
    print("Sorry, you failed.")

#Q4: Calculator
a = float(input("Enter your 1st Number: "))
b = float(input("Enter your 1st Number: "))
op =(input("Enter operator(+,-,*,/,%,**): "))
if op == '+':
    print("THE SUM OF THE 2 NUMBER IS :", a+b)
elif op == '-':
    print("THE DIFFERENCE OF THE 2 NUMBER IS :", a-b)
elif op == '*':
    print("THE PRODUCT OF THE 2 NUMBER IS :", a*b)
elif op == '/':
    print("THE DIVISON OF THE 2 NUMBER IS :", a/b)
elif op == '%':
    print("THE REMAINDER/MODULO OF THE 2 NUMBER IS :", a%b)
elif op == '**':
    print("THE POWER OF THE 2 NUMBER IS ", a**b)    
else:
    print("The performed operation is invalid !")