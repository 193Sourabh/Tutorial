# a = input("Enter the number: ")
# print(f"Multiplication table of {a} is:")
# try:
#    for i in range(1,11):
#         print(f"{int(a)} x {i} = {int(a) * i}")
# except ValueError:
#    print("Invalid input!.")

# print("Some imp line of code")
# print("End of the program")

def func1():
    try:
        l = [1,5,6,7]
        i = int(input("Enter the index: "))
        print(l[i])
        return 1
   
    except:
        print("Some error occurred")
        return 0
    
    finally:
        print("I am always executed")

x = func1()
print(x)