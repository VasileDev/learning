

capitals = {"USA":"Washington D.C.",
            "India": "New Delhi",
            "China": "BeiJing",
            "Russia": "Moscow"}

# see the atributes and methods of a dictionary
#print(dir(capitals))

#print("------------------------------------------------------------------------------")

#
#print(help(capitals))

# print(capitals.get("India2"))

# if capitals.get("Russia"):
#     print("That capital exists")
# else:
#     print("That capital doesn't exist")

# capitals.update({"Germany": "Berlin"})
# capitals.update({"USA": "Detroit"})

# capitals.pop("China")
# capitals.popitem()
# capitals.clear()

# keys = capitals.keys()
# values = capitals.values()

items = capitals.items()

for key, value in items:
    print(f"{key}: {value}")