list_ = ["Roby", "Alex", "Matey"]

for _ in list_:
    print(f"{_}")

for _, __ in enumerate(list_, start=1):
    print(f"{__} is number {_}")