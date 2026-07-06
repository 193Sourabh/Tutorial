# # string slicing
# fruit = "Mango"
# mangoLen = len(fruit)
# print(mangoLen)
# print(fruit[0:4])
# print(fruit[1:4])
# print(fruit[:5])
# print(fruit[0:len(fruit)-3])
# print(fruit[-1:len(fruit)-3])
# print(fruit[-3:-1])
# nm = "harry"
# print(nm[-4:-2])
##Strings are immutable
a = "!!!Sourabh!!!!"
print(len(a))
print(a)
print(a.upper())
print(a.lower())
print(a.rstrip("!"))
print(a.replace("Sourabh","Rathore"))
print(a.split(" "))
blogHeading = "Introduction to jS"
print(blogHeading.capitalize())
str1 = "Welcome to the Console!!!"
print(len(str1))
print(len(str1.center(50)))
print(a.count("Sourabh"))

str1 = "Welcome to the Console!!!"
print(str1.endswith("!!!"))
str1 = "Welcome to the Console!!!"
print(str1.endswith("to",4,10))
str1 = "He's name is Dan. He is an honest man"
print(str1.find("ishh"))
print(str1.index("issh"))
