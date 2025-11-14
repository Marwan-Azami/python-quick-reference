
for n in range(2):
    print(n)


# # do something
# for n in range(2):
#     print(n)
# else:
#     print("Nothing to do here...")
#


# do something
for n in range(20):
    print(n)
    if n % 2 == 0:
        break
else:
    print("Nothing to do here...")


def route(arg):
    match arg:
        case "Me":
            return "ME"
        case "Ma":
            return "MA"
        case _:
            return "NOTHING"

print(route("Ma"))