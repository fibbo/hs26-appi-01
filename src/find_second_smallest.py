def min2(*args):
    if len(args) < 2:
        raise ValueError(f"Not enough elements to determine second smallest: {args}")
    # if len(args) == 1:
    #     return args[0]
    return sorted(args)[1]


print(min2(1, 2, 3, -3, -4, 0))

try:
    print(min2(1))
except ValueError as e:
    print(e)
