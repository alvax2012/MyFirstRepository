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
