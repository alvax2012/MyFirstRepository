from functools import singledispatchmethod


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


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Вектор на плоскости с координатами ({self.x}, {self.y})"

    def __repr__(self):
        return f'Vector({self.x}, {self.y})'

    def dd():
        print('self.x=')


vector = Vector(1, 2)

print(str(vector))
print(repr(vector))


print('==', eval(repr(Vector.dd())))


# class IPAddress:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __str__(self):
#         return f"Вектор на плоскости с координатами ({self.x}, {self.y})"

#     def __repr__(self):
#         return f'Vector({self.x}, {self.y})'

# ip = IPAddress('8.8.1.1')

# print(str(ip))
# print(repr(ip))

class IPAddress:
    @singledispatchmethod
    def __init__(self, date):
        raise TypeError('Аргумент переданного типа не поддерживается')

    @__init__.register(str)
    def __init__str(self, ipaddress):
        self.ipaddress = ipaddress

    @__init__.register
    def __init__list_tuple(self, ipaddress: list | tuple):
        self.ipaddress = '.'.join(map(str, ipaddress))

    def __str__(self):
        return f'{self.ipaddress}'

    def __repr__(self):
        return f"IPAddress('{self.ipaddress}')"


ip = IPAddress('8.8.1.1')

print(str(ip))
print(repr(ip))

ip = IPAddress([1, 1, 10, 10])

print(str(ip))
print(repr(ip))


print()


class PhoneNumber:

    def __init__(self, d):
        self._d = [i for i in d if i.strip()]

    def __str__(self):
        return f'({''.join(self._d[0:3])} {''.join(self._d[3:6])}-{''.join(self._d[6:])})'

    def __repr__(self):
        return f"PhoneNumber({''.join(self._d)}')"


phone1 = PhoneNumber('9173963385')
phone2 = PhoneNumber('918 396 3389')
phone3 = PhoneNumber('919 333 3344')

print(phone1, phone2, phone3, sep=', ')
print([phone1, phone2, phone3])


print()


class AnyClass:
    def __init__(self, **kwargs):
        # self.kwargs = kwargs
        for i in kwargs:
            self.__dict__[i] = kwargs[i]

    def __str__(self):
        # return f"AnyClass: {', '.join(map(lambda x: f'{x}={repr(self.kwargs[x])}', self.kwargs))}"
        return f"AnyClass: {', '.join(map(lambda x: f'{x}={repr(self.__dict__[x])}', self.__dict__))}"

    def __repr__(self):
        # return f"AnyClass({', '.join(map(lambda x: f'{x}={repr(self.kwargs[x])}', self.kwargs))})"
        return f"AnyClass({', '.join(map(lambda x: f'{x}={repr(self.__dict__[x])}', self.__dict__))})"


cowboy = AnyClass(name='John', surname='Marston')

print(str(cowboy))
print(repr(cowboy))


obj = AnyClass(attr1=10, attr2='beegeek', attr3=True, attr4=[
               1, 2, 3], attr5=('one', 'two'), attr6=None)

print(str(obj))
print(repr(obj))

print('-----------')

obj1 = AnyClass(name='Gvido', language='Python', age=67)
obj2 = AnyClass(name='Поколение Python', language='Python', age=4, best=True)

print(obj1, obj2, sep=', ')
print([obj1, obj2])
print((obj1))
print((obj2,))

print()

attrs = {
    'name': 'Guido van Rossum',
    'birth_date': '31.01.1956',
    'age': 67,
    'career': 'python guru'
}
obj = AnyClass(**attrs)
print(obj.name)
print(obj.birth_date)
print(obj.age)
print(obj.career)
