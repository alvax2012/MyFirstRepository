def do_something(elements):
    return (item for item in elements)


def do_something(elements):
    for item in elements:
        yield item
    print('--')


print(*do_something([1, 2, 3]))
