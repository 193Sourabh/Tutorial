# s = {2,4,3,2,5,4,}
# print(s)

# info = {"sourabh", 19, False, 5.9, 19}
# print(info)

# ##Empty set
# empty_set = set()
# print(type(empty_set))

# for value in info:
#     print(value)

# s1 = {1,2,5,6}
# s2 = {3, 6, 7}
# print(s1.union(s2))
# s1.update(s2)
# print(s1,s2)
# cities = {"Tokyo", "Madrid", "Berlim", "Delhi"}
# cities2 = {"Tokyo", "Seoul", "Kabul", "Delhi"}
# print(cities.intersection(cities2))
# cities3 = cities.intersection(cities2)
# print(cities3)
# cities.intersection_update(cities2)
# print(cities)
# cities3 = cities.symmetric_difference(cities2)
# cities3 = cities.difference(cities2)
# print(cities.isdisjoint(cities2))
# print(cities.issuperset(cities2))
# print(cities2.issubset(cities))
# cities.remove("Tokyo")
# cities.discard("Tokyo2")
# item = cities.pop()
# del cities
# cities.clear()
# print(cities)
# print(item)
# print(cities3)
info = {"sourabh", 19, False, 5.9, 19}
if "sourabh" in info:
    print("Yes, sourabh is present in the set")
else:
    print("No, sourabh is not present in the set")