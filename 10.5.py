def simple_sequence():
    begin = 1
    while True:
        for i in range(1, begin+1):
            yield begin
        begin += 1


generator = simple_sequence()

print(next(generator))
print(next(generator))
print(next(generator))
print(next(generator))

print('--')


def alternating_sequence(count=None):
    begin = 1
    while True:
        print('=', begin)
        yield begin

        begin = abs(begin) + 1

        if count == abs(begin)-1:
            break


generator = alternating_sequence()
print(next(generator))
print(next(generator))
print()

generator = alternating_sequence(10)

# print(*generator)

for i in generator:
    print(i)
