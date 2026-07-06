# import time
# timestamp = time.strftime('%H:%M:%S')
# print(timestamp)
# timestamp = time.strftime('%H')
# print(timestamp)
# timestamp = time.strftime('%M')
# print(timestamp)
# timestamp = time.strftime('%S')
# print(timestamp)
import time
timestamp = time.strftime('%H:%M:%S')
print(timestamp)
a = input("Enter your name.\n")
# hour = int(input("Enter hour:\n"))
hour = int(time.strftime('%H'))
if(5 < hour < 12):
    print("Good Morning!",a)
elif(hour > 12):
        if(hour <= 17):
            print("Good afternoon!",a)
        elif(hour >= 24):
            print("Good evening!",a)
else:
    print("Good night!",a)
