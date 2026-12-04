def addition(*numbers):
    result = 0
    for n in numbers:
        result += n

    return result


print(addition(1, 2, 3, 4, 5, 100, -8, 2, -198))

print(1, 2, 3, 4, 5, 6, 7, 8, 9, 1202)


print(min((1, 2, 4, 6, -8)))
print(min([1, 2, 4, 6, -8]))
print(min(1, 2, 4, 6, -8))


text = "Hello"
text2 = "World"

for item in zip(text, text2, [1, 2, 3, 4, 5]):
    print(item)
