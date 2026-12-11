# Range
num = range(5)
print(num) # here range will always from(0, n-1)

# for 1 to 5 
range(1, 6)
# range(start=0, stop, step=1)

# while loop
counter= 1
while counter <= 5:
    print(counter)
    counter += 1
print("End of Code")

# For the triangle pattern with while loop
i = 1
while i <= 5:
    print(i * "*")
    i += 1
print("End of the code")    

# For reverse triangle pattern
i=5
while i> 0:
    print(i*"*")
    i -= 1
print("End Of Code")   

# For Loop

# Q.1 print value from 0 to 4
for i in range(5):
    print(i) 

# Q.2 print value from 1 to 5
for i in range (1, 6):
    print(i)

#Q.3 FInd even number btw 1 to 10
# from Method 1:-
for i in range(1,11):
    if i % 2 == 0:
        print(i)
# from Method 2:-
for i in range (2,11,2): #form range property (start,stop,step)
    print(i)

#Q.4 Write the multipe of 3 in range of(1, 50)
for i in range(1, 51):
    if i % 3 == 0:
        print(i)

# Break & Contiune
# Q1. Multipe of 3 -> stops at 21
for i in range (1, 51):
    if i == 21:
        break
    if i % 3 == 0:
        print(i)
print("Out of loop")        

# Q1. Multipe of 3 -> skips at 21
for i in range (1, 51):
    if i == 21:
        continue
    if i % 3 == 0:
        print(i)
print("Out of loop")        