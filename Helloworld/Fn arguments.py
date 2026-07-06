# def average(a = 9,b = 1):
#     print("The average is", (a+b)/2)


def average(*numbers):
    print(type(numbers))
    sum = 0
    for i in numbers:
        sum += i
    # print("The average is", sum/len(numbers))
    return sum/len(numbers)
# # average(4,5)
# # average(b=9)
c = average(5,6,7,1)
print(c)

# average(b=9,a=21)

# def name(fname,mname="John",lname ="Whatson"):
#     print("Hello",fname,mname,lname)

# name("Amy","Agarwal","Jain")

# average(4, 5, 6,1)

# def name(**name):
#     print(type(name))
#     print("Hello",name["fname"],name["mname"],name["lname"])

# name(fname="Amy",mname="Agarwal",lname="Jain")
