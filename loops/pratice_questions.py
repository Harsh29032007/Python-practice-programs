# Q.1 Print all odd numbers from 1 to 20 
for i in range(1, 20):
    if i % 2 != 0:
        print(i)

# Q.2 Print the table of 57
for i in range (1, 571):
    if i % 57==0:
        print(i)

# Q.3 Print Multipe of 3 but skip 15
for i in range (1, 51):
    if i == 15:
        continue
    if i % 3 ==0:
        print(i)

#* Q.4
a = int(input("Enter num1 : "))
b = int(input("Enter num2 : "))
for i in range(1, 1001):
    if i % a==0 and i % b ==0:
        print("First number divisible by both:",i)
        break