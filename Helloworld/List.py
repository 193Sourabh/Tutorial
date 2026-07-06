marks = [3,5,6, "Sourabh", True,6, 7, 2, 32, 345, 23]
# print(marks)
# print(type(marks))
# print(marks[0])
# print(marks[1])
# print(marks[2])
# print(marks[3])
# print(marks[4])
# print(marks[-3])#Negative indexing
# print(marks[len(marks)-3])#positive
# print(marks[5-3])#positive index
# print(marks[2])#positive index

# if "Sourabh" in marks:
#     print("Yes")
# else:
#     print("No")

# if "6" in marks:
#     print("Yes")
# else:
#     print("No")

# if "So" in "Sourabh":
#     print("Yes")
# else:
#     print("No")
# print(marks)
# print(marks[1:-1])
# print(marks[1:8:2])#start:stop:step

##List comprehension
list = [i*i for i in range(10)]
print(list)
list1 = [i*i for i in range(10) if i%2==0]
print(list1)   