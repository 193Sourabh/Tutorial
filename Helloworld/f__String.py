# name = "Sourabh"
# country = "India"
# print(f"Hello my name is {name} and I am from {country}.")
# print(f"We use f-string like this:Hello my name is {{name}} and I am from {{country}}.")
# price = 49.0999999999
# txt = f"For only {price:.2f} dollars!"
# print(txt)
# print(type(f"{2*30}"))

##Docstring
def sqr(n):
    '''Takes in a number n, returns the square of n'''
    print(n**2)
sqr(5)
print(sqr.__doc__)