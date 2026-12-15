from functools import singledispatchmethod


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
