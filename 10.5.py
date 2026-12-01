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

print()


def alternating_sequence(count=None):
    begin = 1
    while True:
        yield begin
        begin += 1
        if count == abs(begin):
            break


generator = alternating_sequence()
print(next(generator))
print(next(generator))

generator = alternating_sequence(10)

print(*generator)
