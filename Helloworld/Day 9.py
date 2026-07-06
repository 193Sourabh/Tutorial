#Type Casting
a = "1"
# a = 1
b = "2"
# b = 2
print(int(a)+int(b))
# Implicite Typecasting
c = 1.9
d = 8
print(c+d)
# Explicite Typecasting
string = "15"
number = 7
string_number = int(string)
# throws an error if sring is not a valide integer
sum = number + string_number
print(sum)