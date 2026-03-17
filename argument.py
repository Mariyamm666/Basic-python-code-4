# Types of argument:
# 1)Positional
# 2)Keyword
# 3)Default
# 4)variable length/variable number

# 1)Positional
# def personalInfo(fname,lname):
#     print("First Name:",fname)
#     print("Last Name:",lname)
# fname="Mariyam" 
# lname="Khan"
# personalInfo(fname,lname)

# 2)Default
# def cityName(city="Pune"):
#     print(city)
# cityName("Nagpur")
# cityName("Mumbai")
# cityName()

# 3)variable length
def stdName(*name):
    print(name)
stdName("Mariyam","Shrushti","Jahnvi")