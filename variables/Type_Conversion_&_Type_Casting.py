# Type Conversion & Type Casting
# Type conversion is done by the python interpreter automatically,this is implicit & type casting is done by the user manually, this is explicit


# print(1+1.25)->2 # type conversion integer converted automatically to float

age =int(input("enter the age of the person: "))
new_age = age + 1
print("therefore the age of the person will be after one year is :" , new_age)
print(float(new_age))  #type casting , explicit, coverted into float
print(str(new_age + 1))  #type casting , explicit, coverted into string
