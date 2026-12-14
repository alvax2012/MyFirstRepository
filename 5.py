

def c(j):
    k = 2
    print(j)
    print(k)

    def f(x):
        nonlocal k, j
        x += k + j
        k += 1
        j += 1
        return x

    return f


t = c(5)
print(t.__closure__,  t(5))
for var in t.__closure__:
    print('var=', var.cell_contents)
print()


def f(a):
    print(999)

    def g(k=17):
        nonlocal a
        print(a, end=' ')
        a += 1
    return g


g = f(10)
print(g.__closure__, g.__defaults__)
g()
g()

print(777)
print()


def f2(x):
    x += 1
    return x


def cf(f1):
    def wripper(*args):
        return f1(*args)

    return wripper


cf = cf(f2)
print(cf.__closure__, cf(4))


# def cf(x):
#     # def wripper(*args):
#     #     return f1(*args)

#     return f2(x)


# f = cf(f2)
# print(cf.__closure__, f(4))


def ff(*args, **kwarg):
    print(*args, **kwarg)
    return args, kwarg


print(ff(1, 2, 3, sep='--'))


a = [1, 2, 3]
for iii in range(10):
    iii += 1
print(iii)

print()


def bee(i=1):
    # yield 'b'
    i = 7
    print('--')
    yield i
    i += 1
    print('2--')
    yield i
    print('3--')
    # return 'w'


g = bee()
# print(g)
print(next(g))
print(next(g))
# print(next(g))
print()


def even_numbers(begin):
    begin += begin % 2
    while True:
        yield begin
        begin += 2


evens2 = even_numbers(101)

print(next(evens2))
print(next(evens2))

print()


def bee():
    print('--')
    yield 'b'
    yield 'e'
    yield 'e'
    print('--')


t = bee()

print(next(t))
print(next(t))
print(next(t))
# print(next(t))
try:
    print('---')
    print(next(t))
    print(next(t))
    print(next(t))
    print(next(t))
except StopIteration:
    pass

# for elem in bee():
#     print(elem)


def chain(*iterables):
    for it in iterables:
        yield from it


for i in chain('AB', [1, 2], (4, 5), {'name': 'Timur', 'age': 29}):
    print(i, end=' ')
