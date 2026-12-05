from datetime import date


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

        begin = (abs(begin) + 1)*[-1, 1][(abs(begin) + 1) % 2]

        if count == abs(begin)-1:
            break


generator = alternating_sequence()
print(next(generator))
print(next(generator))
print()

generator = alternating_sequence(10)

# print(*generator)

# for i in generator:
#     print(i)


def primes(left, right):
    left = left - 1 if left != 1 else left
    while left != right:
        left += 1
        if all(left % i for i in range(2, left)):
            yield left


generator = primes(1, 15)

print(*generator)

print()


def reverse(sequence):
    for i in range(len(sequence)-1, -1, -1):
        yield sequence[i]


print(*reverse([1, 2, 3, 4, 5]))

print()


def dates(start: date, count: int = None):
    i = 0
    while True:
        try:
            yield date.fromordinal(start.toordinal() + i)
        except ValueError:
            break
        i += 1
        if i == count:
            break


generator = dates(date(2022, 3, 8))

print(next(generator))
print(next(generator))
print(next(generator))

print()
# TEST_6:
generator = dates(date(9999, 1, 7))

for _ in range(348):
    next(generator)

print(next(generator))
print(next(generator))
print(next(generator))
print(next(generator))
print(next(generator))
print(next(generator))
print(next(generator))
print(next(generator))
print(next(generator))
print(next(generator))
print(next(generator))

try:
    print(next(generator))
except StopIteration:
    print('Error')


print()


def card_deck('пик'):


generator = card_deck('пик')

print(next(generator))
print(next(generator))
print(next(generator))
