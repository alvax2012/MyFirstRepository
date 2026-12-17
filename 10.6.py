
from functools import reduce


def do_something(elements):
    return (item for item in elements)


def do_something(elements):
    for item in elements:
        yield item
    print('--')


print(*do_something([1, 2, 3]))
print()


l = [1, 2, [0, 9]]
for i in l:
    if isinstance(i, list):
        i = 888  # i.append('aa')

print(l)

print()


def cubes_of_odds(iterable):
    yield (i**3 for i in iterable if i % 2)
    # for number in iterable:
    #     if number % 2:
    #         yield number ** 3


print(next(*cubes_of_odds([1, 2, 3, 4, 5])))

print()


def is_prime(n):
    if n == 1:
        return False
    return all(n % i for i in range(2, n))


print(is_prime(1))


print()


def count_iterable(iterable):
    return (1 for _ in iterable)
    return max(enumerate(i for i in iterable), key=lambda x: x[0])[0] + 1
    return reduce(lambda x, y: x + 1, enumerate(i for i in iterable), 0)
    return max((i for i, _ in enumerate(iterable, start=1)), default=0)


numbers = iter([1, 2, 3, 4, 5, 6, 7])

print(*count_iterable(numbers))
print()


def all_together(*args):
    return (i for j in args for i in j)


objects = [range(3), 'bee', [1, 3, 5], (2, 4, 6)]

print(*all_together(*objects))

print()


def interleave(*args):
    return (args[i][j] for j in range(len(args[0])) for i in range(len(args)))

    # for j in range(len(args[0])):

    #     for i in range(len(args)):
    #         print(args[i][j], end=' ')


print(*interleave('bee', '123'))
