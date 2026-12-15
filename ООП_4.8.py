from functools import singledispatchmethod
from datetime import date, timedelta


class Negator:
    @singledispatchmethod
    @staticmethod
    def neg(data):
        raise TypeError('Аргумент переданного типа не поддерживается')

    @neg.register
    @staticmethod
    def _from_int_float(data: int | float):
        return -data

    @neg.register(bool)
    @staticmethod
    def _from_bool(data):
        return not data


print(Negator.neg(11.0))
print(Negator.neg(-12))
print(Negator.neg(True))
print(Negator.neg(False))

print()


class Formatter:
    @singledispatchmethod
    @staticmethod
    def format(data):
        raise TypeError('Аргумент переданного типа не поддерживается')

    @format.register(int)
    @staticmethod
    def _from_int(data):
        print(f'Целое число: {data}')

    @format.register(float)
    @staticmethod
    def _from_float(data):
        print(f'Вещественное число: {data}')

    @format.register(tuple)
    @staticmethod
    def _from_tuple(data):
        print(f'Элементы кортежа: {', '.join([repr(i) for i in data])}')

    @format.register(list)
    @staticmethod
    def _from_list(data):
        print(f'Элементы списка: {', '.join([repr(i) for i in data])}')

    @format.register(dict)
    @staticmethod
    def _from_dict(data):
        print(f'Пары словаря: {', '.join([repr(i) for i in data.items()])}')


Formatter.format(1337)
Formatter.format(20.77)

Formatter.format({'Cuphead': 1, 'Mugman': 3})
Formatter.format({1: 'one', 2: 'two'})
Formatter.format({1: True, 0: False})

Formatter.format([10, 20, 30, 40, 50])
Formatter.format(([1, 3], [2, 4, 6]))


class BirthInfo:
    @singledispatchmethod
    def __init__(self, date):
        raise TypeError('Аргумент переданного типа не поддерживается')

    @__init__.register(date)
    def __init__date(self, date_dt):
        self.birth_date = date_dt

    @__init__.register(str)
    def __init__str(self, date_str):
        try:
            self.birth_date = date.fromisoformat(date_str)
        except ValueError:
            raise TypeError('Аргумент переданного типа не поддерживается')

    @__init__.register
    def __init__tuple(self, date_tuple: list | tuple):
        try:
            self.birth_date = date(*date_tuple)
        except (TypeError, ValueError):
            raise TypeError(
                'Аргумент переданного типа не поддерживается') from None

    @property
    def age(self):
        return (date.today() - self.birth_date).days // 365.25


birthinfo1 = BirthInfo('2020-09-18')
birthinfo2 = BirthInfo(date(2010, 10, 10))
birthinfo3 = BirthInfo([2016, 1, 1])

print(birthinfo1.birth_date)
print(birthinfo2.birth_date)
print(birthinfo3.birth_date)

print(birthinfo1.age)
print(birthinfo2.age)
print(birthinfo3.age)


# TEST_9:
birth_dates = [
    ['2020', 1, 1],
    ['2020', '1', '1'],
    (2020, '1', '1'),
    ('2020', '1', '1'),
    (2020, '1', 1),
    ('2020', 1, 1),
    [2020, 1, 32],
    [2020, 13, 1],
    (2020, 1, 32),
    (2020, 13, 1)
]

for birth_date in birth_dates:
    try:
        birthinfo = BirthInfo(birth_date)
    except TypeError as e:
        print(e)
