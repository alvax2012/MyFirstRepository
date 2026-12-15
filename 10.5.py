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


def card_deck(suit=None):
    suits = ['пик', 'треф', 'бубен', 'червей']
    if suit:
        suits.remove(suit)
    ranks = ['2', '3', '4', '5', '6', '7', '8',
             '9', '10', 'валет', 'дама', 'король', 'туз']
    idx = 0

    while True:
        if idx > len(ranks)*len(suits)-1:
            idx = 0

        suit_idx = idx // len(ranks)
        rank_idx = idx % len(ranks)
        # print(idx, suit_idx, rank_idx, len(ranks)*len(suits))
        yield f'{ranks[rank_idx]} {suits[suit_idx]}'
        idx += 1


generator = card_deck('треф')

# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))

generator = card_deck('треф')
cards = [next(generator) for _ in range(40)]

print(*cards)


def numbers(start):
    if not isinstance(start, int):
        raise TypeError('Аргументом должно быть целое число')
    yield start
    yield from numbers(start + 1)


for index, number in enumerate(numbers(3)):
    if index > 5:
        break
    print(number)


print()


def matrix_by_elem(matrix):
    for i in matrix:
        yield from i


matrix = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]

print(*matrix_by_elem(matrix))

print()


def palindromes(n=1):
    while True:
        # print('=', n)
        yield from (i for i in range(n, n+1) if str(i) == str(i)[::-1])
        n += 1
        # print('==', n)


# def palindromes():
#     yield from (k for k in range(56) if str(k) == str(k)[::-1])

generator = palindromes()
# print(next(generator))
# print(next(generator))

for _ in range(12):
    print(next(generator))

# print(*numbers)

print()


# def numbers(start):
#     if not isinstance(start, int):
#         raise TypeError('Аргументом должно быть целое число')
#     yield start
#     yield from numbers(start + 1)


# for index, number in enumerate(numbers(3)):
#     if index > 5:
#         break
#     print(number)


# def flatten(nested_list, l=[]):
#     for i in nested_list:
#         if isinstance(i, list):
#             flatten(i)
#         else:
#             l.append(i)
#     return l


def flatten(nested_list):
    for i in nested_list:
        if isinstance(i, list):
            yield from flatten(i)
            # yield from i
        else:
            return
        yield i

    # if isinstance(i, list):
    #     flatten(i)
    # else:
    #     l.append(i)


generator = flatten([[1, 2], [[3]], [[4], 5]])

print(*generator)


# def tt():
#     yield from (i for i in range(10, 11) if str(i) == str(i)[::-1])


# print(next(tt()))
