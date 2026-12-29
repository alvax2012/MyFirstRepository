from datetime import date, timedelta, datetime

from collections import namedtuple
for index, (name, ip) in enumerate(set(((1, 2), (3, 4))), 1):
    print(f'{index}. {name} --- {ip}')


print()


Person = namedtuple('Person', ['name', 'nationality', 'sex', 'birth', 'death'])

persons = [Person('E. M. Ashe', 'American', 'male', 1867, 1941),
           Person('Goran Aslin', 'Swedish', 'male', 1980, 0),
           Person('Erik Gunnar Asplund', 'Swedish', 'male', 1885, 1940),
           Person('Genevieve Asse', 'French', 'female', 1949, 0),
           Person('Irene Adler', 'Swedish', 'female', 2005, 0),
           Person('Sergio Asti', 'Italian', 'male', 1926, 0),
           Person('Olof Backman', 'Swedish', 'male', 1999, 0),
           Person('Alyson Hannigan', 'Swedish', 'female', 1940, 1987),
           Person('Dana Atchley', 'American', 'female', 1941, 2000),
           Person('Monika Andersson', 'Swedish', 'female', 1957, 0),
           Person('Shura_Stone', 'Russian', 'male', 2000, 0),
           Person('Jon Bale', 'Swedish', 'male', 2000, 0)]

# li = iter(persons)


def pers_min(persons):
    # m = persons[0].bird
    m = next(persons)
    k = 1
    for i in persons:
        if i.birth < m.birth:
            m = i.name
        # k += 1
    return m


print(pers_min(i for i in persons if i.nationality ==
      'Swedish' and i.death == 0 and i.sex == 'male'))
print(max((i for i in persons if i.nationality == 'Swedish' and i.death !=
      0 and i.sex == 'male'), key=lambda x: x.birth).name)

# print(persons[1])

it = iter([1, 2, 3])

# for i in it:
#     print(i)


def tt(it):
    yield from it


print('=',  '--', *tt(it), '==', *it)
print()


def parse_ranges(ranges: str):
    j = 1
    for i in (k for i in ranges.split(',') for k in i.split('-')):
        if j % 2 == 0:
            yield from range(int(i0), int(i)+1)
        j += 1
        i0 = i


def parse_ranges(ranges):
    inter1 = (rang.split('-') for rang in ranges.split(','))
    return (i for inter in inter1 for i in range(int(inter[0]), int(inter[1])+1))


print(*parse_ranges('1-2,4-4,8-10'))


numbers = ((a, b) for a, b in ([1, 2], [3, 4]))

for a, b in numbers:
    print(range(a, b + 1))


def filter_names(names, ignore_char, max_names):
    names_ignore_char = (
        i for i in names if i[0].upper() != ignore_char.upper())
    names_ignore_num = (i for i in names_ignore_char if i.isalpha())
    i = 1
    for _ in names_ignore_num:
        if i > max_names:
            break
        yield _
        i += 1


def filter_names(names, ignore_char, max_names):
    ignore_char = ignore_char.lower()

    filtered_by_first_char = (
        name for name in names
        if not name.lower().startswith(ignore_char)
    )

    filtered_by_digits = (
        name for name in filtered_by_first_char
        if not any(ch.isdigit() for ch in name)
    )

    for name, _ in zip(filtered_by_digits, range(max_names)):
        yield name


def filter_names(names, ignore_char, max_names):
    f_names_1 = (name for name in names if name.lower()
                 [0] != ignore_char.lower())
    f_names_2 = (name for name in f_names_1 if all(
        not n.isnumeric() for n in name))

    yield from (name for i, name in enumerate(f_names_2, 1) if i <= max_names)


def filter_names(names, ignore_char, max_names):
    start_without_chars = (
        name for name in names if not name.startswith(ignore_char.upper()))
    start_without_digits = (
        name for name in start_without_chars if all(map(str.isalpha, name)))

    for _ in range(max_names):
        try:
            yield next(start_without_digits)
        except StopIteration:
            return


data = ['Dima', 'Timur', 'Arthur', 'Anri20', 'Arina', 'German', 'Ruslan']

print(*filter_names(data, 'D', 3))

print()

with open('data.csv', encoding='utf-8') as file:
    file_lines = (line for line in file)
    line_values = (line.rstrip().split(',') for line in file_lines)
    line_values_a = (i for i in line_values if i[2] == 'a')
    print(sum(int(i[1]) for i in line_values_a))

    # for line in file:
    #     print(line.strip('\n'))

    # data = file.read()
    # print(type(data))
    # for line in data.splitlines():
    #     print(line.split(','))

with open('data.csv', encoding='utf-8') as file:
    data_rows = (line.strip().split(',') for line in file)
    total_a_round = sum(int(amt) for _, amt, rnd in data_rows if rnd == 'a')
    print(total_a_round, type(data_rows))

print()


def years_days(year):
    return (date(year, 1, 1) + timedelta(days=i) for i in range(367) if date(year, 1, 1) + timedelta(days=i) < date(year+1, 1, 1))


def years_days(year):
    start = date(year, 1, 1)
    end = date(year + 1, 1, 1)
    return (date.fromordinal(i) for i in range(start.toordinal(), end.toordinal()))


def years_days(year):
    first_day = date(year, 1, 1)
    days_in_year = (date(year+1, 1, 1) - date(year, 1, 1)).days

    yield from (first_day + timedelta(days=i) for i in range(days_in_year))


dates = years_days(2022)

print(next(dates))
print(next(dates))
print(next(dates))
print(next(dates))


print(datetime(2022, 12, 31).date())

print()


def nonempty_lines(file):
    with open(file, encoding='utf-8') as fl:
        line_strip = (line.strip('\n') for line in fl if line.strip())
        yield from (line if len(line) <= 25 else '...' for line in line_strip)

    # return data_rows

    # file_lines = (line for line in file)
    # line_values = (line.rstrip().split(',') for line in file_lines)
    # line_values_a = (i for i in line_values if i[2] == 'a')


lines = nonempty_lines('file1.txt')

print(*lines)


print('--')


def txt_to_dict(file='planets.txt'):
    d = {}
    with open(file, encoding='utf-8') as fl:
        # line_strip = ((eval(repr(l.strip('\n')))) for l in fl)
        line_strip = (l.strip('\n') if l.strip() else ' = ' for l in fl)
        line_t = ((k, v)
                  for l in line_strip for k, v in [l.split('=', 1)])
        # yield from line_strip
        for l in line_t:
            if l != (' ', ' '):
                # print(l)
                d[l[0].strip()] = l[1].strip()
            else:
                # print(d)
                yield d
                d = {}
        yield d


def planet_features(file):
    features = {}
    for _ in range(4):
        key, value = file.readline().strip().split(' = ')
        features[key] = value
    return features


def txt_to_dict():
    with open('planets.txt') as file:
        line = 'lets some yield'
        while line:
            # print('==', line)
            yield planet_features(file)
            line = file.readline()
            print('==', line)


def txt_to_dict():
    with open('planets.txt', encoding='utf-8') as file:
        res = [i.split('\n') for i in file.read().split('\n\n')]
        yield from ({j.split(' = ')[0]: j.split(' = ')[1] for j in i} for i in res)


planets = txt_to_dict()

print(*planets)

print()


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def __str__(self):
        return f'Rectangle({self.length}, {self.width})'
        # Rectangle( < длина прямоугольника > , < ширина прямоугольника > )

    def __repr__(self):
        return f"Rectangle({self.length}, {self.width})"

    def dd(self):
        pass

    def gg(self):
        pass


rectangle = Rectangle(1, 2)

print(str(rectangle))
print(repr(rectangle))


print(dir(Rectangle))
print(dir(rectangle))
print()
print(rectangle.__dict__)
print(Rectangle.__dict__)

print()


def unique(iterable):
    d = set()
    return (i for i in iterable if not (i in d or d.add(i)))


numbers = [1, 2, 2, 3, 4, 5, 5, 5]

print(*unique(numbers))

# d = {1: 2, 3: 4}
# for i in [1, 3, 6, 6]:
#     if d.setdefault(i, True):
#         print(d.items())

# print('---', d.items())
