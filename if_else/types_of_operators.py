# arithmetic_operators

print(5+3)
print(5-3)
print(5*3)
print(5/3) # this will give float value
print(5//3) # this will give integer value
print(5 % 3) # modulo -> this will give remainder
print(5**3) # this will give power value

#assignment operators
x = 5
x += 3 # x=x+3
print(x)
# Different Types of Assignment operators: += , -= , *= , /= , //= , %= , **= 

# Operators Precedence
ans = 3+2*5
print(ans)
ans = (3+2)*5
print(ans)
# both will give different output because of operator precedence. And the oder of precedence is: () , ** , * , / , // , % , + , -

# Comparison Operators
# types of the comparison operators are: >, <, >=, <=, !=, ==(equal to) and =(this is assignment operator)
print(5>3)

# Logical Operators
# types of logical operators are: and , or , not
print(5>3 or 7<9) # this will give True because one of the condition is True
print(5>3 and 7<9) # this will give True because both the condition is True
print(not(5>3)) # this will give False because 5>3 is True and not True is False